from threading import get_ident

from django.db import transaction
from django.db.models.signals import post_save
from django.dispatch import Signal
from django.test import SimpleTestCase, TransactionTestCase

from .models import Entry
from .rectangle import Rectangle


class SignalTests(SimpleTestCase):
    def test_send_waits_for_receiver(self):
        events = []
        signal = Signal()

        def record(sender, **kwargs):
            events.append("receiver finished")
            return "done"

        signal.connect(record)
        events.append("before send")
        responses = signal.send(sender=self)
        events.append("after send")
        self.assertEqual(events, ["before send", "receiver finished", "after send"])
        self.assertEqual(responses, [(record, "done")])

    def test_receiver_runs_on_calling_thread(self):
        signal = Signal()

        def identify(sender, **kwargs):
            return get_ident()

        signal.connect(identify)
        caller_thread = get_ident()
        self.assertEqual(signal.send(sender=self), [(identify, caller_thread)])


class TransactionTests(TransactionTestCase):
    def test_caller_rollback_undoes_receiver_write(self):
        def record_save(sender, instance, using, **kwargs):
            # bulk_create skips post_save, avoiding a recursive signal.
            Entry.objects.using(using).bulk_create([Entry(label="receiver")])

        post_save.connect(record_save, sender=Entry)
        self.addCleanup(post_save.disconnect, record_save, sender=Entry)
        with transaction.atomic():
            Entry.objects.create(label="caller")
            self.assertCountEqual(
                Entry.objects.values_list("label", flat=True), ["caller", "receiver"]
            )
            transaction.set_rollback(True)
        self.assertFalse(Entry.objects.exists())


class RectangleTests(SimpleTestCase):
    def test_iteration(self):
        rectangle = Rectangle(8, 3)
        self.assertEqual(list(rectangle), [{"length": 8}, {"width": 3}])

    def test_dimensions_require_integers(self):
        with self.assertRaises(TypeError):
            Rectangle(8, "3")
