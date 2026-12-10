"""Confirm the two families the organizers asked for before closing confirmations.

Thiago (Piu) e família and Tia São e Zé Maria, matched by the responsible's phone.
Idempotent and a no-op where those accounts do not exist (e.g. a fresh database).
"""
from django.db import migrations
from django.utils import timezone

RESPONSIBLE_PHONES = ('24999490094', '24988164796')


def confirm(apps, schema_editor):
    User = apps.get_model('guests', 'User')
    Guest = apps.get_model('guests', 'Guest')
    now = timezone.now()
    users = User.objects.filter(phone__in=RESPONSIBLE_PHONES)
    family_users = list(users.values_list('pk', flat=True))
    users.update(attendance='yes', attendance_updated_at=now)
    Guest.objects.filter(family__responsible_id__in=family_users).update(attendance='yes', attendance_updated_at=now)


class Migration(migrations.Migration):
    dependencies = [('guests', '0004_guest_phone')]
    operations = [migrations.RunPython(confirm, migrations.RunPython.noop)]
