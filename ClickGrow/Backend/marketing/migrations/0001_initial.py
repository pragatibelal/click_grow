from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(
            name="NewsletterSubscriber",
            fields=[("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")), ("email", models.EmailField(max_length=254, unique=True)), ("subscribed_at", models.DateTimeField(auto_now_add=True))],
        ),
        migrations.CreateModel(
            name="StrategyCall",
            fields=[("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")), ("name", models.CharField(max_length=100)), ("email", models.EmailField(max_length=254)), ("company", models.CharField(blank=True, max_length=120)), ("monthly_revenue", models.CharField(blank=True, max_length=60)), ("message", models.TextField(max_length=1500)), ("created_at", models.DateTimeField(auto_now_add=True))],
            options={"ordering": ["-created_at"]},
        ),
    ]
