width = int(input('กว้างd'))
hight = int(input('ยาว'))

def area (width, hight):
    reg = width * hight
    tri = (1/2) * width * hight
    print(f'reg = {reg} and tri = {tri}')
    return (reg, tri)

area_reg, area_tri = area(width, hight)
print(f'พื้นที่สี่เหลื่ยม: {area_reg}')
print(f'พื้นที่สามเหลื่ยม: {area_tri}')