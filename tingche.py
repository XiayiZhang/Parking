import math

def a(d, e=0.0, l=0):
    if d < 2.4 or l < 5.0: 
        return "尺寸不行"
    
    # 常数
    djx = math.sqrt(32.1025)  # 2.25² + 5.2² = 32.1025
    
    # 计算角度
    sin_a = (d + e) / djx
    if sin_a > 1:  # 防止asin参数大于1
        return "宽度不行"
    
    a = math.asin(sin_a)
    b = math.atan(2.25/5.2)
    o = math.pi/2 - (a - b)
    
    if o < math.pi/4:
        return f"角度不行"
    
    c = 2.25 / math.sin(o) 
    n = l / c
    
    return f"{math.degrees(o):.1f}, {int(n)}个"

print(a(15.1, 0, 5))
print(a(13.25, 0, 6.8))
print(a(4.7, 0, 4.4))
print(a(25.0, 0, 4.7))
print(a(21.0, 0, 2.3),"食堂")
print(a(41.25, 0, 4.7),"社团")