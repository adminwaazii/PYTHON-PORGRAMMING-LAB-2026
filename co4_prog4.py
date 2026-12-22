class Time:
    def __init__(self,hour,minutes,seconds):
        self.hour=hour
        self.minutes=minutes
        self.seconds=seconds

    def __add__(self,t):
        s=self.seconds+t.seconds
        m=self.minutes+t.minutes
        h=self.hour+t.hour
        if s>=60:
            m+=1
            s-=60
        if m>=60:
            h+=1
            m-=60
        return Time(h,m,s)

    def display(self):
        print(self.hour,"hour:",self.minutes,"minutes:",self.seconds,"seconds")

t1=Time(10,45,50)
t2=Time(12,30,30)
t3=t1+t2
t3.display()
