# cook your dish here
if __name__=="__main__":
    t=int(input())
    for _ in range(t):
        a,b,x,y=map(int,input().split())
        if b>a:
            print("YES" if x>=(b-a)else "NO")
        elif a>b:
            print("YES" if y>=(a-b) else "NO")
        else:
            print("YES")