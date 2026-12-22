"""FR-011–019, BR-03, IC-02. Compute a peak over a union of half-open ranges."""

from collections import Counter, defaultdict
from datetime import date, timedelta
from decimal import Decimal as D, ROUND_HALF_UP
from itertools import combinations_with_replacement, product
import math
from django.db.models import Q, Avg
from . import core as c
from .models import *


def money(n):
    return int(D(n).quantize(D(1), rounding=ROUND_HALF_UP))


def periods(start, end, size, rate, area):
    while start < end:
        stop = min(end, start + timedelta(days=size))
        amount = money(rate * area * (stop - start).days)
        c.require(amount > 0, "Tiền kỳ sau làm tròn phải dương.")
        yield start, stop, amount
        start = stop


def active_intervals(start, end, exclude=None):
    today = c.today()
    qs = (
        CapacityReservation.objects.filter(start_date__lt=end)
        .exclude(booking_id=exclude)
        .filter(
            Q(status="HELD", hold_until__gt=c.now(), end_date__gt=start)
            | Q(status="COMMITTED", end_date__gt=start)
            | Q(
                status="COMMITTED",
                booking__end_date__lte=today,
                booking__checked_out_at=None,
                booking__status__in=["IN_STORAGE", "TERMINATED", "CONFIRMED"],
            )
        )
    )
    return qs.values_list(
        "booking__listing_id",
        "booking_id",
        "booking__area_m2",
        "start_date",
        "end_date",
        "status",
        "booking__end_date",
        "booking__status",
        "booking__checked_out_at",
    )


def occupancy(l, start, end, exclude=None, cache=None):
    slots = (
        cache.slots[l.pk] if cache else active_intervals(start, end, exclude).filter(booking__listing=l)
    )
    segments = defaultdict(list)
    today = cache.today if cache else c.today()
    for _, bid, area, a, last, status, booking_end, state, returned in slots:
        if (
            status == "COMMITTED"
            and booking_end <= today
            and state in ("IN_STORAGE", "TERMINATED", "CONFIRMED")
            and not returned
            and last == booking_end
        ):
            last = end
        if last > start:
            segments[(bid, area)].append((max(start, a), min(end, last)))
    changes = Counter()
    for (bid, area), ranges in segments.items():
        last = start
        for a, z in sorted(ranges):
            if z <= last:
                continue
            changes[max(a, last)] += area
            changes[z] -= area
            last = z
    peak = used = 0
    for d in sorted(changes):
        used += changes[d]
        peak = max(peak, used)
    return l.capacity_m2 - peak, [bid for bid, area in segments]


def haversine(l, q):
    if q.get("lat") is None:
        return None
    a, b, x, y = map(lambda n: math.radians(float(n)), [l.latitude, l.longitude, q["lat"], q["lon"]])
    h = math.sin((a - x) / 2) ** 2 + math.cos(a) * math.cos(x) * math.sin((b - y) / 2) ** 2
    return D(str(12742 * math.asin(min(1, math.sqrt(h)))))


def reputation(org, side, minimum):
    qs = Review.objects.filter(status="ACTIVE").exclude(author_org=org)
    qs = (
        qs.filter(booking__listing__warehouse__organization=org)
        if side == "HOST"
        else qs.filter(booking__renter_org=org)
    )
    return D("0.5") if qs.count() < minimum else D(str(qs.aggregate(a=Avg("score"))["a"])) / 5


def valid_documents(start, end):
    return WarehouseDocument.objects.filter(status="APPROVED").filter(
        Q(valid_from__isnull=True) | Q(valid_from__lte=start),
        Q(valid_until__isnull=True) | Q(valid_until__gte=end - timedelta(days=1)),
    )


def documents(w, start, end, certs, cache=None):
    docs = (
        cache.docs[w.pk]
        if cache
        else set(valid_documents(start, end).filter(warehouse=w).values_list("document_type", flat=True))
    )
    return {"SAFETY", *certs} <= docs


def allowed_pairs(version):
    return {
        frozenset(p)
        for p in CompatibilityRule.objects.filter(version=version, compatible=True).values_list(
            "group_a__code", "group_b__code"
        )
    }


class SearchInputs:
    """One request only. Booking writes always use fresh queries under the listing lock."""

    def __init__(self, q, start, end, version):
        from django.db.models import Count, Sum, F

        self.today = c.today()
        self.validated = validate(q)
        self.slots = defaultdict(list)
        self.cargo = defaultdict(set)
        self.docs = defaultdict(set)
        self.services = defaultdict(set)
        self.policies = defaultdict(lambda: defaultdict(set))
        slots = active_intervals(start, end)
        for row in slots:
            self.slots[row[0]].append(row)
        for bid, code in CargoDeclarationLine.objects.filter(
            booking_id__in=slots.values("booking_id")
        ).values_list("booking_id", "cargo_group__code"):
            self.cargo[bid].add(code)
        for wid, doc in valid_documents(start, end).values_list("warehouse_id", "document_type"):
            self.docs[wid].add(doc)
        for lid, code in ListingService.objects.filter(
            service__active=True, service__code__in=q.get("services", [])
        ).values_list("listing_id", "service__code"):
            self.services[lid].add(code)
        for lid, code, k in ListingCargoPolicy.objects.values_list(
            "listing_id", "cargo_group__code", "policy"
        ):
            self.policies[lid][k].add(code)
        self.hosts = set(
            OrganizationRole.objects.filter(
                role="HOST", status="APPROVED", organization__status="VERIFIED"
            ).values_list("organization_id", flat=True)
        )
        self.pairs = allowed_pairs(version)
        self.stats = {
            r["booking__listing__warehouse__organization_id"]: (r["n"], r["total"])
            for r in Review.objects.filter(status="ACTIVE", author_org_id=F("booking__renter_org_id"))
            .values("booking__listing__warehouse__organization_id")
            .annotate(n=Count("pk"), total=Sum("score"))
        }


def validate(q):
    start, end = date.fromisoformat(q["start"]), date.fromisoformat(q["end"])
    area = D(q["area"])
    c.require(start < end and area > 0 and area == area.quantize(D(".01")), "X-DATE / X-CAP")
    c.require(
        q["lines"]
        and all(r["group"] in ("G1", "G2", "G3", "G4") and r["excluded"] is True for r in q["lines"]),
        "X-EXCL",
    )
    c.require(q.get("region") or q.get("radius") is not None, "X-GEO")
    c.require(
        (q.get("lat") is None) == (q.get("lon") is None)
        and (q.get("radius") is None or q.get("lat") is not None and D(q["radius"]) > 0),
        "X-GEO",
    )
    return start, end, area


def check(l, q, org, version, extension=None, cache=None):
    start, end, area = cache.validated if cache else validate(q)
    first = extension.end_date if extension else start
    free, others = occupancy(l, first, end, extension and extension.pk, cache)
    w = l.warehouse
    groups = {r["group"] for r in q["lines"]}
    if cache:
        policies = cache.policies[l.pk]
        nearby = policies["NEARBY"] | {g for bid in others for g in cache.cargo[bid]}
        pairs = cache.pairs
        approved = w.organization_id in cache.hosts
    else:
        policies = defaultdict(set)
        for code, k in ListingCargoPolicy.objects.filter(listing=l).values_list(
            "cargo_group__code", "policy"
        ):
            policies[k].add(code)
        nearby = policies["NEARBY"] | set(
            CargoDeclarationLine.objects.filter(booking__in=others).values_list(
                "cargo_group__code", flat=True
            )
        )
        pairs = allowed_pairs(version)
        approved = c.approved(w.organization, "HOST") and c.approved(org, "RENTER")

    def temp(r):
        low, high = r.get("low"), r.get("high")
        if low is None and high is None:
            return r["group"] != "G3"
        return (
            None not in (low, high, l.temp_min, l.temp_max)
            and l.temp_min <= D(low) <= D(high) <= l.temp_max
        )

    dist = haversine(w, q)
    conditions = {
        "X-STATUS": l.status == "ACTIVE"
        and w.status == "ACTIVE"
        and org.pk != w.organization_id
        and approved,
        "X-DATE": l.available_from <= start and end <= l.available_to,
        "X-CAP": free >= area,
        "X-TERM": l.min_days <= (end - start).days <= l.max_days,
        "X-CARGO": groups <= policies["ACCEPT"] and not groups & policies["REJECT"],
        "X-COMPAT": all(
            frozenset(p) in pairs
            for p in [*combinations_with_replacement(groups, 2), *product(groups, nearby)]
        ),
        "X-TEMP": all(temp(r) for r in q["lines"]),
        "X-CERT": documents(w, first, end, q.get("certs", []), cache),
        "X-GEO": (not q.get("region") or q["region"].casefold() == w.region_code.casefold())
        and (q.get("radius") is None or dist <= D(q["radius"])),
    }
    return [k for k, ok in conditions.items() if not ok], free, dist


def search(u, org, q):
    c.allow(c.capable(u, "trade", org) and c.approved(org, "RENTER"))
    start, end, area = validate(q)
    c.require(start >= c.today(), "X-DATE")
    pv = c.current(ParameterVersion)
    cv = c.current(CompatibilityVersion)
    profile = RankingProfile.objects.get(parameter_version=pv, code=q["profile"])
    cache = SearchInputs(q, start, end, cv)
    results = []
    errors = Counter()
    for l in SpaceListing.objects.select_related("warehouse").filter(status="ACTIVE"):
        failed, free, km = check(l, q, org, cv, cache=cache)
        if failed:
            errors.update(failed)
            continue
        price = sum(a for _, _, a in periods(start, end, pv.period_days, l.daily_rate, area))
        services = set(q.get("services", []))
        met = len(cache.services[l.pk])
        n, total = cache.stats.get(l.warehouse.organization_id, (0, 0))
        results.append(
            dict(
                listing=l,
                free=free,
                price=price,
                distance=km,
                fit=area / free,
                service=D(met) / len(services) if services else D(1),
                review_count=n,
                neutral=n < pv.review_min,
                reputation=D("0.5") if n < pv.review_min else D(total) / n / 5,
                warning=bool(q.get("budget") and price > int(q["budget"])),
            )
        )
    for key in ["price", "distance", "fit", "service", "reputation"]:
        values = [r[key] for r in results if r[key] != None]
        if values:
            lo, hi = min(values), max(values)
        for r in results:
            score = r[key]
            if key in ("price", "distance"):
                score = D("0.5") if score == None else D(1) if hi == lo else D(hi - score) / D(hi - lo)
            r.setdefault("scores", {})[key] = score
            r["score"] = r.get("score", 0) + score * getattr(profile, key + "_weight")
    return sorted(results, key=lambda r: (-r["score"], -r["reputation"], r["listing"].pk)), dict(errors)
