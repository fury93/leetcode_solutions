class Solution:
    def trafficSignal(self, timer: int) -> str:
        res = "Invalid"
        match timer:
            case 0: res = "Green"
            case 30: res = "Orange"
            case t if 30 < t <= 90: res = "Red"
        return res