# ======================================================================
# CATALOG URLS
# ======================================================================
"""
URL configuration for dj_catalogs application.

Provides RESTful API endpoints for all medical catalogs:
- Clinical states and assessments
- Medications and dosage management
- Diagnosis and medical history
- Procedures and specialties
- Consultation management
- Symptoms and body systems
"""
from django.urls import include, path
from rest_framework.routers import DefaultRouter

from dj_catalogs.presentation.v1.viewsets import (
    # Clinical States & Assessment
    GeneralStateViewSet,
    SeverityLevelViewSet,

    # Consultation Management
    ReasonForConsultationViewSet,
    AppointmentTypeViewSet,

    # Diagnosis & Medical History
    DiagnosisTypeViewSet,
    AntecedentCategoryViewSet,
    AntecedentViewSet,
    HabitViewSet,
    AllergyViewSet,

    # Medications & Dosage
    MedicationViewSet,
    DosageUnitViewSet,
    DosageFrequencyViewSet,
    MedicalProductViewSet,

    # Procedures & Specialties
    ProcedureCategoryViewSet,
    ProcedureViewSet,
    ProcedureConsentViewSet,
    SpecialtyViewSet,

    # Symptoms & Body Systems
    SymptomViewSet,
    BodySystemViewSet,
    SystemSymptomViewSet,
)

# ======================================================================
# ROUTER CONFIGURATION
# ======================================================================

router = DefaultRouter()

# Clinical States & Assessment
router.register('general-state', GeneralStateViewSet)
router.register('severity-level', SeverityLevelViewSet)

# Consultation Management
router.register('reason-for-consultation', ReasonForConsultationViewSet)
router.register('appointment-type', AppointmentTypeViewSet)

# Diagnosis & Medical History
router.register('diagnosis-type', DiagnosisTypeViewSet)
router.register('antecedent-category', AntecedentCategoryViewSet)
router.register('antecedent', AntecedentViewSet)
router.register('habit', HabitViewSet)
router.register('allergy', AllergyViewSet)

# Medications & Dosage
router.register('medication', MedicationViewSet)
router.register('dosage-unit', DosageUnitViewSet)
router.register('dosage-frequency', DosageFrequencyViewSet)
router.register('medical-product', MedicalProductViewSet)

# Procedures & Specialties
router.register('procedure-category', ProcedureCategoryViewSet)
router.register('procedure', ProcedureViewSet)
router.register('procedure-consent', ProcedureConsentViewSet)
router.register('specialty', SpecialtyViewSet)

# Symptoms & Body Systems
router.register('symptom', SymptomViewSet)
router.register('body-system', BodySystemViewSet)
router.register('system-symptom', SystemSymptomViewSet)

# ======================================================================
# URL PATTERNS
# ======================================================================

urlpatterns = [
    path('api/v1/', include(router.urls))
]
