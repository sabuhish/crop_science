from rest_framework import serializers

from .models import Crop, CropCategory


class CropCategorySerializer(serializers.ModelSerializer):
	class Meta:
		model = CropCategory
		fields = ["id", "name", "description", "created_at"]
		read_only_fields = ["id", "created_at"]


class CropListSerializer(serializers.ModelSerializer):
	category_name = serializers.CharField(
		source="category.name", read_only=True
	)

	class Meta:
		model = Crop
		fields = [
			"id",
			"name",
			"scientific_name",
			"category",
			"category_name",
			"description",
			"growth_duration_days",
			"water_requirements",
			"created_at",
			"updated_at",
		]
		read_only_fields = ["id", "created_at", "updated_at"]


class CropDetailSerializer(serializers.ModelSerializer):
	category = CropCategorySerializer(read_only=True)
	category_id = serializers.PrimaryKeyRelatedField(
		queryset=CropCategory.objects.all(),
		source="category",
		write_only=True,
		error_messages={
			"does_not_exist": "Category with id {pk_value} does not exist.",
			"incorrect_type": "Category id must be an integer.",
		},
	)

	class Meta:
		model = Crop
		fields = [
			"id",
			"name",
			"scientific_name",
			"category",
			"category_id",
			"description",
			"growth_duration_days",
			"water_requirements",
			"created_at",
			"updated_at",
		]
		read_only_fields = ["id", "created_at", "updated_at"]
