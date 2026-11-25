"""Пакет алгоритмической обработки числовых рядов."""
from .generator import random_series, sine_series, trend_series, integer_series
from .stats import mean, median, spread, summarize, sign_counts
from .moving_average import simple_moving_average, centered_moving_average, exponential_moving_average
from .io_json import save_series_json, load_series_json
from .io_file import load_series_txt, load_series_csv, load_series_auto
from .moving_average import simple_moving_average_deque, benchmark_moving_average
from .deque_average import centered_moving_average_deque, exponential_moving_average_deque

__all__ = [
    "random_series",
    "sine_series",
    "trend_series",
    "integer_series",
    "mean",
    "median",
    "spread",
    "summarize",
    "sign_counts",
    "simple_moving_average",
    "centered_moving_average",
    "exponential_moving_average",
    "save_series_json",
    "load_series_json",
    "load_series_txt",
    "load_series_csv",
    "load_series_auto",
    "simple_moving_average_deque",
    "benchmark_moving_average",
    "centered_moving_average_deque",
    "exponential_moving_average_deque",
]
