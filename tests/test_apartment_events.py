import pytest

from src.manager import Manager
from src.models import ApartmentEvent, Parameters


def test_load_additional_data_and_events_report():
    manager = Manager(Parameters())
    manager.load_additional_data()

    assert isinstance(manager.apartment_events, list)
    assert all(isinstance(event, ApartmentEvent) for event in manager.apartment_events)

    valid_apartment_key = next(iter(manager.apartments.keys()))
    unsolved_events = manager.generate_apartment_events_report(valid_apartment_key, only_unsolved=True)
    all_events = manager.generate_apartment_events_report(valid_apartment_key, only_unsolved=False)

    assert all(not event.solved for event in unsolved_events)
    assert len(all_events) >= len(unsolved_events)

    with pytest.raises(ValueError):
        manager.generate_apartment_events_report("nieistniejacy-klucz")