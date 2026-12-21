class TimeMap:

    def __init__(self):
        self.map = dict()

    def set(self, key:  str, value: str, timestamp: int) -> None:
        x = self.map.get(key,None)
        if x:
            self.map[key].append((value,timestamp))
        else:
            self.map[key]=[(value,timestamp)]
             
    def get(self, key: str, timestamp: int) -> str:
        x = self.map.get(key, None)
        if x:
            l,r=0,len(x)-1
            best=0
            while l<=r:
                mid = (l+r)//2
                t = x[mid][1]
                value = x[mid][0]
                if t==timestamp:
                    return value
                elif t < timestamp:
                    best=mid
                    l=mid+1
                else:
                    r=mid-1
            if x[best][1] < timestamp:
                return x[best][0]
        return ""  

        
