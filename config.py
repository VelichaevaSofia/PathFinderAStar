#вес передвижений
from utils.constants import OBSTACLE, ROAD, GROUND, SAND

MOVE_COST = {
    ROAD: 1,
    GROUND: 3,
    SAND: 5,
    OBSTACLE: float('inf'),  #непроходимо
}