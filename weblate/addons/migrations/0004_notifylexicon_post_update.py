from django.db import migrations

from weblate.addons.events import EVENT_POST_UPDATE
from weblate.addons.utils import adjust_addon_events


def add_post_update_event(apps, schema_editor):
    """Subscribe installed Notify Lexicon add-ons to the post-update event."""
    adjust_addon_events(
        apps,
        schema_editor,
        ["weblate.vendasta.notifylexicon"],
        [EVENT_POST_UPDATE],
        [],
    )


class Migration(migrations.Migration):
    dependencies = [
        ("addons", "0003_alter_event_event"),
    ]

    operations = [migrations.RunPython(add_post_update_event, elidable=True)]
