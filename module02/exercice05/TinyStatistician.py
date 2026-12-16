import statistics

class TinyStatistician:
    def __init__(self):
        pass

    def mean(self, x):
        if not x or len(x) == 0:
            return None
        return sum(x) / len(x)

    def median(self, x):
        if x is None or len(x) == 0:
            return None
            
        s = sorted(x)
        n = len(s)
        mid = n // 2
        
        if n % 2 == 0:
            return float((s[mid - 1] + s[mid]) / 2)
            
        return float(s[mid])


    def quartiles(self, x):
        if x is None or len(x) == 0:
            return None
        if len(x) == 1:
            return [float(x[0]), float(x[0])]
    
        s = sorted(x)
        mid = len(s) // 2
    
    # Découpage en deux moitiés selon la parité de la taille
        lower = s[:mid]
        upper = s[mid:] if len(s) % 2 == 0 else s[mid + 1:]
    
        return [float(statistics.median(lower)), float(statistics.median(upper))]

    def var(self, x):
        if x is None or len(x) == 0:
            return None
        
        mean = sum(x) / len(x)

        return float(sum((val - mean) ** 2 for val in x) / len(x))


    def std(self, x):
        if x is None or len(x) == 0:
            return None
        
        mean = sum(x) / len(x)
        var = sum((val - mean) ** 2 for val in x) / len(x)

        return float(var ** 0.5)
