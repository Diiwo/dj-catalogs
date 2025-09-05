# ======================================================================
# Imports
# ======================================================================

from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from dj_catalogs.infrastructure.catalogs import (
    GeneralState,
    SeverityLevel,
    ReasonForConsultation,
    AppointmentType,
    DiagnosisType,
    AntecedentCategory,
    Antecedent,
    Habit,
    Allergy,
    Medication,
    DosageUnit,
    DosageFrequency,
    ProcedureCategory,
    Procedure,
    ProcedureConsent,
    MedicalProduct,
    Symptom,
    BodySystem,
    SystemSymptom,
    Specialty
)

from dj_catalogs.presentation.v1.serializers import (
    GeneralStateSerializer,
    SeverityLevelSerializer,
    ReasonForConsultationSerializer,
    AppointmentTypeSerializer,
    DiagnosisTypeSerializer,
    AntecedentCategorySerializer,
    AntecedentSerializer,
    HabitSerializer,
    AllergySerializer,
    MedicationSerializer,
    DosageUnitSerializer,
    DosageFrequencySerializer,
    ProcedureCategorySerializer,
    ProcedureSerializer,
    ProcedureConsentSerializer,
    MedicalProductSerializer,
    SymptomSerializer,
    BodySystemSerializer,
    SystemSymptomSerializer,
    SpecialtySerializer
)

from dj_core_utils.presentation.mixins import (
    ActionSerializerMixin,
    UniversalStateQuerysetMixin,
    UniversalStateSoftDeleteMixin,
)

# Removed CatalogService - using standard Django patterns

# ======================================================================
# UserViewSet - authenticated user managemen
# ======================================================================


class BaseUserCatalogViewSet(
    ActionSerializerMixin,
    UniversalStateSoftDeleteMixin,
    UniversalStateQuerysetMixin,
    viewsets.ModelViewSet
):
    """
    Base ViewSet for catalogs with:
    - Filter by user and global values ​​(`UserOwnedManager`)
    - Logical deletion (`universal_state`)
    - Different serializers per action
    """

    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return self.get_queryset_for_user()

    def get_queryset_for_user(self):
        # Standard Django implementation with UserOwnedManager
        base_queryset = super().get_queryset()
        return self.queryset.model.objects.for_user(self.request.user, queryset=base_queryset)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class GeneralStateViewSet(BaseUserCatalogViewSet):
    queryset = GeneralState.objects.all()
    serializer_class = GeneralStateSerializer


class SeverityLevelViewSet(BaseUserCatalogViewSet):
    queryset = SeverityLevel.objects.all()
    serializer_class = SeverityLevelSerializer


class ReasonForConsultationViewSet(BaseUserCatalogViewSet):
    queryset = ReasonForConsultation.objects.all()
    serializer_class = ReasonForConsultationSerializer


class AppointmentTypeViewSet(BaseUserCatalogViewSet):
    queryset = AppointmentType.objects.all()
    serializer_class = AppointmentTypeSerializer


class DiagnosisTypeViewSet(BaseUserCatalogViewSet):
    queryset = DiagnosisType.objects.all()
    serializer_class = DiagnosisTypeSerializer


class AntecedentCategoryViewSet(BaseUserCatalogViewSet):
    queryset = AntecedentCategory.objects.all()
    serializer_class = AntecedentCategorySerializer


class AntecedentViewSet(BaseUserCatalogViewSet):
    queryset = Antecedent.objects.all()
    serializer_class = AntecedentSerializer


class HabitViewSet(BaseUserCatalogViewSet):
    queryset = Habit.objects.all()
    serializer_class = HabitSerializer


class AllergyViewSet(BaseUserCatalogViewSet):
    queryset = Allergy.objects.all()
    serializer_class = AllergySerializer


class MedicationViewSet(BaseUserCatalogViewSet):
    queryset = Medication.objects.all()
    serializer_class = MedicationSerializer


class DosageUnitViewSet(BaseUserCatalogViewSet):
    queryset = DosageUnit.objects.all()
    serializer_class = DosageUnitSerializer


class DosageFrequencyViewSet(BaseUserCatalogViewSet):
    queryset = DosageFrequency.objects.all()
    serializer_class = DosageFrequencySerializer


class ProcedureCategoryViewSet(BaseUserCatalogViewSet):
    queryset = ProcedureCategory.objects.all()
    serializer_class = ProcedureCategorySerializer


class ProcedureViewSet(BaseUserCatalogViewSet):
    queryset = Procedure.objects.all()
    serializer_class = ProcedureSerializer


class ProcedureConsentViewSet(BaseUserCatalogViewSet):
    queryset = ProcedureConsent.objects.all()
    serializer_class = ProcedureConsentSerializer


class MedicalProductViewSet(BaseUserCatalogViewSet):
    queryset = MedicalProduct.objects.all()
    serializer_class = MedicalProductSerializer


class SymptomViewSet(BaseUserCatalogViewSet):
    queryset = Symptom.objects.all()
    serializer_class = SymptomSerializer


class BodySystemViewSet(BaseUserCatalogViewSet):
    queryset = BodySystem.objects.all()
    serializer_class = BodySystemSerializer


class SystemSymptomViewSet(BaseUserCatalogViewSet):
    queryset = SystemSymptom.objects.all()
    serializer_class = SystemSymptomSerializer


class SpecialtyViewSet(BaseUserCatalogViewSet):
    queryset = Specialty.objects.all()
    serializer_class = SpecialtySerializer
