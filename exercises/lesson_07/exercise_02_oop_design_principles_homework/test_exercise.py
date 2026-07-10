import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
sys.modules.pop("exercise", None)

import pytest

from exercise import (
    Circle,
    Square,
    Triangle,
    ShapeFactory,
    EventEmitter,
    ReportFormatter,
    CSVFormatter,
    ReportEngine,
)


def test_shape_factory_creates_circle():
    c = ShapeFactory.create("circle", radius=5)
    assert isinstance(c, Circle)
    assert c.radius == 5


def test_shape_factory_creates_triangle():
    t = ShapeFactory.create("tri", base=3, height=4)
    assert isinstance(t, Triangle)


def test_shape_factory_unknown_raises():
    with pytest.raises(ValueError, match="Unknown shape: hexagon"):
        ShapeFactory.create("hexagon")


def test_event_emitter_calls_handler():
    emitter = EventEmitter()
    received = []
    emitter.on("login", lambda user: received.append(user))
    emitter.emit("login", "Alice")
    assert received == ["Alice"]


def test_event_emitter_multiple_handlers_in_order():
    emitter = EventEmitter()
    order = []
    emitter.on("login", lambda user: order.append(f"handler1:{user}"))
    emitter.on("login", lambda user: order.append(f"handler2:{user}"))
    emitter.emit("login", "Bob")
    assert order == ["handler1:Bob", "handler2:Bob"]


def test_event_emitter_no_handlers_does_not_raise():
    emitter = EventEmitter()
    emitter.emit("nothing_registered")  # should not raise


def test_report_formatter_is_abstract():
    with pytest.raises(TypeError):
        ReportFormatter()


def test_csv_formatter():
    fmt = CSVFormatter()
    rows = [{"name": "Alice", "score": 95}, {"name": "Bob", "score": 82}]
    result = fmt.format("Scores", rows)
    assert result == "# Scores\nname,score\nAlice,95\nBob,82"


def test_csv_formatter_empty_rows():
    fmt = CSVFormatter()
    assert fmt.format("Empty", []) == ""


def test_report_engine_uses_injected_formatter():
    engine = ReportEngine(CSVFormatter())
    rows = [{"name": "Alice", "score": 95}]
    assert engine.generate("Scores", rows) == "# Scores\nname,score\nAlice,95"
