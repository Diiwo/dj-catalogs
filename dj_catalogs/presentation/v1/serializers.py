
from rest_framework import serializers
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


# ======================================================================
# General state of the pacient
# ======================================================================


class GeneralStateSerializer(serializers.ModelSerializer):
    class Meta:
        model = GeneralState
        fields = '__all__'
        read_only_fields = ['id', 'user']


class SeverityLevelSerializer(serializers.ModelSerializer):
    class Meta:
        model = SeverityLevel
        fields = '__all__'
        read_only_fields = ['id', 'user']


# ======================================================================
# Medical consultation
# ======================================================================


class ReasonForConsultationSerializer(serializers.ModelSerializer):
    class Meta:
        model = ReasonForConsultation
        fields = '__all__'
        read_only_fields = ['id', 'user']


class AppointmentTypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = AppointmentType
        fields = '__all__'
        read_only_fields = ['id', 'user']


# ======================================================================
# Diagnosis and antecedent
# ======================================================================


class DiagnosisTypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = DiagnosisType
        fields = '__all__'
        read_only_fields = ['id', 'user']


class AntecedentCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = AntecedentCategory
        fields = '__all__'
        read_only_fields = ['id', 'user']


class AntecedentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Antecedent
        fields = '__all__'
        read_only_fields = ['id', 'user']

# ======================================================================
# Life Style
# ======================================================================


class HabitSerializer(serializers.ModelSerializer):
    class Meta:
        model = Habit
        fields = '__all__'
        read_only_fields = ['id', 'user']


class AllergySerializer(serializers.ModelSerializer):
    class Meta:
        model = Allergy
        fields = '__all__'
        read_only_fields = ['id', 'user']


# ======================================================================
# Medication (systems_review)
# ======================================================================


class MedicationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Medication
        fields = '__all__'
        read_only_fields = ['id', 'user']


class DosageUnitSerializer(serializers.ModelSerializer):
    class Meta:
        model = DosageUnit
        fields = '__all__'
        read_only_fields = ['id', 'user']


class DosageFrequencySerializer(serializers.ModelSerializer):
    class Meta:
        model = DosageFrequency
        fields = '__all__'
        read_only_fields = ['id', 'user']


# ======================================================================
# Procedures
# ======================================================================


class ProcedureCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = ProcedureCategory
        fields = '__all__'
        read_only_fields = ['id', 'user']


class ProcedureSerializer(serializers.ModelSerializer):
    class Meta:
        model = Procedure
        fields = '__all__'
        read_only_fields = ['id', 'user']


class ProcedureConsentSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProcedureConsent
        fields = '__all__'
        read_only_fields = ['id', 'user']


# ======================================================================
# Supplies
# ======================================================================


class MedicalProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = MedicalProduct
        fields = '__all__'
        read_only_fields = ['id', 'user']


# ======================================================================
# Symptoms and systems
# ======================================================================


class SymptomSerializer(serializers.ModelSerializer):
    class Meta:
        model = Symptom
        fields = '__all__'
        read_only_fields = ['id', 'user']


class BodySystemSerializer(serializers.ModelSerializer):
    class Meta:
        model = BodySystem
        fields = '__all__'
        read_only_fields = ['id', 'user']


class SystemSymptomSerializer(serializers.ModelSerializer):
    class Meta:
        model = SystemSymptom
        fields = '__all__'
        read_only_fields = ['id', 'user']


# ======================================================================
# Catalogs for users
# =====================================================================


class SpecialtySerializer(serializers.ModelSerializer):
    class Meta:
        model = Specialty
        fields = '__all__'
        read_only_fields = ['id', 'user']
