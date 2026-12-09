from PIL import Image, ImageDraw
import math


def create_smooth_red_circle():
    # 创建透明背景
    img = Image.new('RGBA', (17, 17), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # 中心坐标和半径
    center = (8, 8)
    radius = 6.5  # 稍小一点的半径让边缘更自然

    # 绘制主圆形（半透明红色）
    draw.ellipse([
        center[0] - radius,
        center[1] - radius,
        center[0] + radius,
        center[1] + radius
    ], fill=(255, 0, 0, 180))  # 红色，中等透明度

    return img


# 创建并保存图片
image = create_smooth_red_circle()
image.save("red_circle.png")
print("平滑半透明红色小球已保存！")