from django.db import models


class CropCategory(models.Model):
	name = models.CharField(max_length=100, unique=True)
	description = models.TextField(blank=True, default="")
	created_at = models.DateTimeField(auto_now_add=True)

	class Meta:
		verbose_name_plural = "crop categories"
		ordering = ["name"]

	def __str__(self):
		return self.name


class Crop(models.Model):
	WATER_CHOICES = [
		("low", "Low"),
		("medium", "Medium"),
		("high", "High"),
	]

	name = models.CharField(max_length=100)
	scientific_name = models.CharField(max_length=150)
	category = models.ForeignKey(
		CropCategory,
		on_delete=models.CASCADE,
		related_name="crops",
	)
	description = models.TextField(blank=True, default="")
	growth_duration_days = models.IntegerField()
	water_requirements = models.CharField(
		max_length=6,
		choices=WATER_CHOICES,
	)
	created_at = models.DateTimeField(auto_now_add=True)
	updated_at = models.DateTimeField(auto_now=True)

	class Meta:
		ordering = ["name"]
		indexes = [
			models.Index(fields=["name"]),
			models.Index(fields=["scientific_name"]),
			models.Index(fields=["category"]),
			models.Index(fields=["water_requirements"]),
		]

	def __str__(self):
		return f"{self.name} ({self.scientific_name})"
