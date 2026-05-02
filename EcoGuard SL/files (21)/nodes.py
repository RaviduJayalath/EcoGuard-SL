"""EcoGuard SL — District node definitions."""
from dataclasses import dataclass
from typing import Optional

@dataclass
class Node:
    district: str
    lat: float
    lon: float
    aqi: Optional[int]       = None
    no2: Optional[float]     = None
    pm25: Optional[float]    = None
    status: Optional[str]    = None
    ai_reasoning: Optional[str] = None

NODES: list[Node] = [
    Node("Ampara",       7.2975, 81.6750),
    Node("Anuradhapura", 8.3324, 80.4105),
    Node("Badulla",      6.9892, 81.0575),
    Node("Batticaloa",   7.7170, 81.7010),
    Node("Colombo",      6.9344, 79.8540),
    Node("Galle",        6.0355, 80.2155),
    Node("Gampaha",      7.0911, 79.9958),
    Node("Hambantota",   6.1245, 81.1240),
    Node("Jaffna",       9.6644, 80.0158),
    Node("Kalutara",     6.5862, 79.9610),
    Node("Kandy",        7.2912, 80.6324),
    Node("Kegalle",      7.2514, 80.3444),
    Node("Kilinochchi",  9.3855, 80.4005),
    Node("Kurunegala",   7.4870, 80.3645),
    Node("Mannar",       8.9812, 79.9055),
    Node("Matale",       7.4695, 80.6234),
    Node("Matara",       5.9490, 80.5458),
    Node("Monaragala",   6.8715, 81.3488),
    Node("Mullaitivu",   9.2662, 80.8124),
    Node("Nuwara Eliya", 6.9712, 80.7671),
    Node("Polonnaruwa",  7.9355, 81.0492),
    Node("Puttalam",     8.0335, 79.8322),
    Node("Ratnapura",    6.6822, 80.3995),
    Node("Trincomalee",  8.5711, 81.2335),
    Node("Vavuniya",     8.7540, 80.4988),
]
