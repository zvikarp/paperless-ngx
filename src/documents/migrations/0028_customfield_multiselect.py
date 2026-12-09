from django.db import migrations
from django.db import models


class Migration(migrations.Migration):
    dependencies = [("documents", "0027_documentbarcode")]

    operations = [
        migrations.AddField(
            model_name="customfieldinstance",
            name="value_multiselect",
            field=models.JSONField(null=True),
        ),
        migrations.AlterField(
            model_name="customfield",
            name="data_type",
            field=models.CharField(
                verbose_name="data type",
                max_length=50,
                editable=False,
                choices=[
                    ("string", "String"),
                    ("url", "URL"),
                    ("date", "Date"),
                    ("boolean", "Boolean"),
                    ("integer", "Integer"),
                    ("float", "Float"),
                    ("monetary", "Monetary"),
                    ("documentlink", "Document Link"),
                    ("select", "Select"),
                    ("multiselect", "Multi-select"),
                    ("longtext", "Long Text"),
                ],
            ),
        ),
    ]
