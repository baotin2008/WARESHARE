from decimal import Decimal
from django import forms as f
from django.utils import timezone
from datetime import timedelta
from .models import *
from identity.forms import CreateAccount


def choices(options):
    return [(x, x) for x in options]


def date(label):
    return f.DateField(label=label, widget=f.DateInput(format="%Y-%m-%d", attrs={"type": "date"}))


def num(label, required=False):
    return f.DecimalField(label=label, required=required, max_digits=12, decimal_places=2)


class Registration(CreateAccount):
    full_name = f.CharField(label="Người đại diện", max_length=200)
    legal_name = f.CharField(label="Tên doanh nghiệp", max_length=250)
    enterprise_code = f.CharField(label="Mã số doanh nghiệp", max_length=50)
    address = f.CharField(label="Địa chỉ")
    roles = f.MultipleChoiceField(
        label="Vai trò đăng ký",
        widget=f.CheckboxSelectMultiple,
        choices=[("HOST", "Host · Cho thuê"), ("RENTER", "Renter · Thuê kho")],
    )


class Search(f.Form):
    region = f.CharField(label="Tỉnh, thành phố", required=False, max_length=50)
    area = f.DecimalField(
        label="Diện tích (m²)", min_value=Decimal("0.01"), max_digits=12, decimal_places=2
    )
    start = date("Ngày bắt đầu")
    end = date("Ngày trả kho (không tính tiền)")
    profile = f.ChoiceField(
        label="Ưu tiên",
        choices=[
            ("BALANCED", "Cân bằng"),
            ("PRICE", "Giá thấp"),
            ("NEAR", "Gần nhất"),
            ("TRUST", "Uy tín"),
        ],
    )
    budget = f.IntegerField(label="Ngân sách (VND)", min_value=1, required=False)
    lat = f.DecimalField(
        label="Vĩ độ tham chiếu", min_value=-90, max_value=90, decimal_places=6, required=False
    )
    lon = f.DecimalField(
        label="Kinh độ tham chiếu", min_value=-180, max_value=180, decimal_places=6, required=False
    )
    radius = num("Bán kính tối đa (km)")
    certs = f.CharField(label="Mã chứng nhận, cách nhau bằng dấu phẩy", required=False)
    services = f.ModelMultipleChoiceField(
        queryset=ServiceCatalog.objects.filter(active=True),
        label="Dịch vụ",
        required=False,
        widget=f.CheckboxSelectMultiple,
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["services"].label_from_instance = lambda s: s.name


class Cargo(f.Form):
    group = f.ChoiceField(label="Nhóm hàng")
    description = f.CharField(label="Tên hàng")
    packaging = f.CharField(label="Bao bì", max_length=100)
    quantity = f.DecimalField(label="Số lượng", max_digits=14, decimal_places=3, min_value=0)
    unit = f.CharField(label="Đơn vị", max_length=30)
    weight = f.DecimalField(label="Khối lượng (kg)", max_digits=14, decimal_places=3, min_value=0)
    value = f.IntegerField(label="Giá trị khai báo (VND)", min_value=0)
    hs = f.CharField(label="Mã HS (nếu có)", required=False, max_length=20)
    low = num("Nhiệt độ thấp nhất (°C)")
    high = num("Nhiệt độ cao nhất (°C)")
    excluded = f.BooleanField(label="Tôi xác nhận hàng không thuộc danh mục loại trừ.")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["group"].choices = [
            (g.code, g.code + " · " + g.name) for g in CargoGroup.objects.all()
        ]

    def clean(self):
        d = super().clean()
        if d.get("quantity") == 0:
            self.add_error("quantity", "Số lượng phải dương.")
        if d.get("group") == "G3" or d.get("low") is not None or d.get("high") is not None:
            if d.get("low") is None or d.get("high") is None or d["low"] > d["high"]:
                self.add_error("low", "X-TEMP · Nhập đủ khoảng nhiệt độ hợp lệ.")
        return d


CargoSet = f.formset_factory(Cargo, extra=0, min_num=1, validate_min=True)


class WarehouseForm(f.ModelForm):
    file = f.FileField(label="Hồ sơ an toàn PDF, PNG hoặc JPEG")
    until = date("Có hiệu lực đến hết ngày")

    class Meta:
        model = Warehouse
        fields = ["name", "address", "region_code", "latitude", "longitude"]
        labels = dict(
            name="Tên kho",
            address="Địa chỉ",
            region_code="Tỉnh, thành phố",
            latitude="Vĩ độ",
            longitude="Kinh độ",
        )
        widgets = {"address": f.Textarea(attrs={"rows": 2})}


class Listing(f.ModelForm):
    groups = f.ModelMultipleChoiceField(
        queryset=CargoGroup.objects.all(),
        widget=f.CheckboxSelectMultiple,
        label="Nhóm hàng nhận (nhóm còn lại sẽ bị từ chối)",
    )
    nearby = f.ModelMultipleChoiceField(
        queryset=CargoGroup.objects.all(),
        widget=f.CheckboxSelectMultiple,
        label="Hàng lưu gần",
        required=False,
    )
    services = f.ModelMultipleChoiceField(
        queryset=ServiceCatalog.objects.filter(active=True),
        widget=f.CheckboxSelectMultiple,
        label="Dịch vụ",
        required=False,
    )
    independent = f.BooleanField(label="Vùng này không chồng lấn với tin đăng khác.")
    available_from = date("Từ ngày")
    available_to = date("Đến trước ngày")

    class Meta:
        model = SpaceListing
        fields = [
            "zone_code",
            "zone_description",
            "capacity_m2",
            "available_from",
            "available_to",
            "min_days",
            "max_days",
            "daily_rate",
            "deposit_override",
            "temp_min",
            "temp_max",
        ]
        labels = dict(
            zone_code="Mã vùng",
            zone_description="Mô tả vùng",
            capacity_m2="Diện tích (m²)",
            min_days="Số ngày tối thiểu",
            max_days="Tối đa",
            daily_rate="VND/m²/ngày",
            deposit_override="Cọc riêng (VND)",
            temp_min="Nhiệt độ tối thiểu",
            temp_max="Nhiệt độ tối đa",
        )
        widgets = {"zone_description": f.Textarea(attrs={"rows": 2})}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for k in ("groups", "nearby", "services"):
            self.fields[k].label_from_instance = lambda s: s.name


class WarehouseUpdate(WarehouseForm):
    file = f.FileField(label="Bổ sung hoặc gia hạn hồ sơ", required=False)
    until = date("Hồ sơ có hiệu lực đến hết ngày")
    kind = f.CharField(label="Loại hồ sơ (SAFETY hoặc mã chứng nhận)", initial="SAFETY", max_length=30)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["until"].required = False


class Revision(f.ModelForm):
    available_from = date("Từ ngày")
    available_to = date("Đến trước ngày")

    class Meta(Listing.Meta):
        fields = Listing.Meta.fields[1:]


class Insurance(f.ModelForm):
    valid_from = date("Từ ngày")
    valid_to = date("Đến ngày")
    attachment = f.FileField(label="Chứng nhận (nếu có)", required=False)

    class Meta:
        model = InsuranceReference
        fields = ["certificate_no", "insured_value", "valid_from", "valid_to"]
        labels = dict(certificate_no="Số chứng nhận", insured_value="Giá trị bảo hiểm (VND)")
