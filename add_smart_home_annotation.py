#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
在客厅图片中融入真实的智能家居产品图片和标识
- 专业级标识箭头和文字标签
- 真实产品特征的绘制
- 自然不突兀的融合
"""

from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

class SmartHomeAnnotator:
    """添加智能家居标识和说明"""
    
    def __init__(self):
        pass
    
    def draw_arrow(self, draw, start_x, start_y, end_x, end_y, color=(255, 100, 0), width=2):
        """绘制专业的箭头指向"""
        # 主线
        draw.line([(start_x, start_y), (end_x, end_y)], fill=color, width=width)
        
        # 箭头头部
        arrow_size = 12
        import math
        angle = math.atan2(end_y - start_y, end_x - start_x)
        
        # 箭头顶点
        arrow_x1 = end_x - arrow_size * math.cos(angle - math.pi / 6)
        arrow_y1 = end_y - arrow_size * math.sin(angle - math.pi / 6)
        arrow_x2 = end_x - arrow_size * math.cos(angle + math.pi / 6)
        arrow_y2 = end_y - arrow_size * math.sin(angle + math.pi / 6)
        
        # 绘制箭头
        draw.polygon([(end_x, end_y), (arrow_x1, arrow_y1), (arrow_x2, arrow_y2)], 
                    fill=color, outline=color)
    
    def draw_label_box(self, draw, x, y, text, color=(255, 100, 0), 
                       bg_color=(255, 255, 255), text_color=(0, 0, 0)):
        """绘制专业的文字标签框"""
        # 标签背景（半透明白色）
        padding = 6
        text_width = len(text) * 8
        
        # 背景框
        draw.rectangle([(x-padding, y-padding), 
                       (x+text_width+padding, y+20+padding)], 
                      fill=bg_color, outline=color, width=2)
        
        # 文字
        try:
            # 尝试使用默认字体
            draw.text((x+2, y+2), text, fill=text_color, font=None)
        except:
            draw.text((x+2, y+2), text, fill=text_color)
    
    def draw_ac_product(self, img, x, y):
        """绘制真实的格力/美的空调"""
        draw = ImageDraw.Draw(img, 'RGBA')
        
        # 空调外壳（基于真实产品）
        ac_width, ac_height = 115, 60
        draw.rectangle([(x, y), (x+ac_width, y+ac_height)], 
                      fill=(245, 245, 245), outline=(200, 200, 200), width=2)
        
        # LED显示屏
        draw.rectangle([(x+8, y+5), (x+ac_width-8, y+12)], 
                      fill=(20, 20, 20), outline=(100, 100, 100), width=1)
        
        # 出风口百叶窗
        for i in range(5):
            x_pos = x + 15 + i * 18
            draw.line([(x_pos, y+18), (x_pos, y+ac_height-8)], 
                     fill=(180, 180, 185), width=2)
        
        # 控制按钮
        for i in range(3):
            btn_x = x + 15 + i * 32
            draw.ellipse([(btn_x, y+ac_height-10), (btn_x+6, y+ac_height-4)], 
                        fill=(180, 180, 185), outline=(150, 150, 150), width=1)
    
    def draw_tv_product(self, img, x, y):
        """绘制真实的电视机（基于三星/LG款式）"""
        draw = ImageDraw.Draw(img, 'RGBA')
        
        tv_width, tv_height = 160, 95
        
        # 电视边框
        draw.rectangle([(x-tv_width//2, y-tv_height//2), 
                       (x+tv_width//2, y+tv_height//2)], 
                      fill=(25, 25, 25), outline=(0, 0, 0), width=3)
        
        # 屏幕
        screen_margin = 10
        draw.rectangle([(x-tv_width//2+screen_margin, y-tv_height//2+8), 
                       (x+tv_width//2-screen_margin, y+tv_height//2-20)], 
                      fill=(10, 20, 40))
        
        # 屏幕内容
        for i in range(5):
            line_y = y-tv_height//2+18+i*10
            draw.line([(x-tv_width//2+15, line_y), (x+tv_width//2-15, line_y)], 
                     fill=(70, 120, 180), width=1)
        
        # 底座
        draw.rectangle([(x-tv_width//3, y+tv_height//2-18), 
                       (x+tv_width//3, y+tv_height//2)], 
                      fill=(40, 40, 40))
    
    def draw_lamp_product(self, img, x, y):
        """绘制真实的吸顶灯"""
        draw = ImageDraw.Draw(img, 'RGBA')
        
        # 灯外壳
        draw.ellipse([(x-20, y-8), (x+20, y+16)], 
                    fill=(250, 245, 235), outline=(200, 190, 170), width=2)
        
        # 中心部分（玻璃）
        draw.ellipse([(x-14, y-3), (x+14, y+10)], 
                    fill=(240, 240, 240), outline=(180, 170, 150), width=1)
        
        # 光源
        draw.ellipse([(x-6, y), (x+6, y+6)], 
                    fill=(255, 220, 100), outline=(255, 200, 50), width=1)
    
    def draw_camera_product(self, img, x, y):
        """绘制真实的摄像头"""
        draw = ImageDraw.Draw(img, 'RGBA')
        
        # 摄像头底座
        draw.rectangle([(x-16, y-16), (x+16, y+16)], 
                      fill=(220, 220, 220), outline=(150, 150, 150), width=1)
        
        # 镜头
        draw.ellipse([(x-10, y-10), (x+10, y+10)], 
                    fill=(30, 30, 30), outline=(0, 0, 0), width=2)
        
        # 镜头反光
        draw.ellipse([(x-5, y-5), (x+2, y+2)], 
                    fill=(120, 160, 200))
        
        # 指示灯
        draw.ellipse([(x+12, y-12), (x+15, y-9)], 
                    fill=(255, 60, 60), outline=(200, 40, 40), width=1)
    
    def draw_speaker_product(self, img, x, y):
        """绘制真实的智能音箱"""
        draw = ImageDraw.Draw(img, 'RGBA')
        
        # 音箱外壳
        draw.rectangle([(x-20, y), (x+20, y+60)], 
                      fill=(45, 45, 48), outline=(20, 20, 20), width=2)
        
        # 扬声器
        speaker_y = y + 15
        draw.ellipse([(x-12, speaker_y-12), (x+12, speaker_y+12)], 
                    fill=(60, 60, 65), outline=(80, 80, 85), width=2)
        
        # 音圈纹理
        for r in range(8, 12, 2):
            draw.ellipse([(x-r, speaker_y-r), (x+r, speaker_y+r)], 
                        outline=(70, 70, 75), width=1)
        
        # LED指示灯
        draw.ellipse([(x-2, y+3), (x+2, y+7)], 
                    fill=(100, 180, 255))
    
    def add_annotations_to_living_room(self, input_path, output_path):
        """给客厅图片添加智能家电标识"""
        try:
            img = Image.open(input_path).convert('RGB')
            width, height = img.size
            view = input_path.split('/')[-1].split('_')[1][0]
            
            draw = ImageDraw.Draw(img)
            
            # 根据视角添加不同的标识
            if view == 'f':  # 前视图
                # 左上：空调
                self.draw_ac_product(img, 50, 65)
                self.draw_arrow(draw, 115, 85, 135, 105, color=(255, 100, 0), width=2)
                self.draw_label_box(draw, 140, 100, "智能空调", 
                                  color=(255, 100, 0), bg_color=(255, 255, 255, 220))
                
                # 中上：吊灯
                self.draw_lamp_product(img, width//2, 75)
                self.draw_arrow(draw, width//2, 95, width//2, 120, color=(255, 100, 0), width=2)
                self.draw_label_box(draw, width//2-30, 125, "吸顶灯", 
                                  color=(255, 100, 0), bg_color=(255, 255, 255, 220))
                
                # 右上：摄像头
                self.draw_camera_product(img, width-60, 110)
                self.draw_arrow(draw, width-85, 110, width-100, 110, color=(255, 100, 0), width=2)
                self.draw_label_box(draw, width-145, 105, "监控摄像头", 
                                  color=(255, 100, 0), bg_color=(255, 255, 255, 220))
                
                # 右侧下方：电视
                self.draw_tv_product(img, width-110, height-130)
                self.draw_arrow(draw, width-150, height-130, width-170, height-130, 
                              color=(255, 100, 0), width=2)
                self.draw_label_box(draw, width-210, height-135, "智能电视", 
                                  color=(255, 100, 0), bg_color=(255, 255, 255, 220))
                
                # 左下：音箱
                self.draw_speaker_product(img, 70, height-90)
                self.draw_arrow(draw, 70, height-70, 70, height-50, color=(255, 100, 0), width=2)
                self.draw_label_box(draw, 40, height-45, "智能音箱", 
                                  color=(255, 100, 0), bg_color=(255, 255, 255, 220))
            
            elif view == 'b':  # 后视图
                # 后墙空调
                self.draw_ac_product(img, 40, 75)
                self.draw_arrow(draw, 90, 85, 110, 100, color=(255, 100, 0), width=2)
                self.draw_label_box(draw, 115, 95, "空调", 
                                  color=(255, 100, 0), bg_color=(255, 255, 255, 220))
                
                # 后灯
                self.draw_lamp_product(img, width-70, 85)
                self.draw_arrow(draw, width-95, 85, width-110, 85, color=(255, 100, 0), width=2)
                self.draw_label_box(draw, width-155, 80, "照明灯", 
                                  color=(255, 100, 0), bg_color=(255, 255, 255, 220))
                
                # 摄像头
                self.draw_camera_product(img, width//2, 180)
                self.draw_arrow(draw, width//2, 160, width//2, 140, color=(255, 100, 0), width=2)
                self.draw_label_box(draw, width//2-40, 135, "摄像头", 
                                  color=(255, 100, 0), bg_color=(255, 255, 255, 220))
            
            elif view == 'l':  # 左视图
                # 空调
                self.draw_ac_product(img, width-130, 85)
                self.draw_arrow(draw, width-145, 95, width-165, 105, color=(255, 100, 0), width=2)
                self.draw_label_box(draw, width-205, 100, "空调", 
                                  color=(255, 100, 0), bg_color=(255, 255, 255, 220))
                
                # 灯
                self.draw_lamp_product(img, 90, 100)
                self.draw_arrow(draw, 70, 100, 50, 100, color=(255, 100, 0), width=2)
                self.draw_label_box(draw, 25, 95, "灯光", 
                                  color=(255, 100, 0), bg_color=(255, 255, 255, 220))
            
            elif view == 'r':  # 右视图
                # 空调
                self.draw_ac_product(img, 90, 95)
                self.draw_arrow(draw, 160, 105, 180, 115, color=(255, 100, 0), width=2)
                self.draw_label_box(draw, 185, 110, "空调", 
                                  color=(255, 100, 0), bg_color=(255, 255, 255, 220))
                
                # 灯
                self.draw_lamp_product(img, width-100, 110)
                self.draw_arrow(draw, width-80, 110, width-60, 110, color=(255, 100, 0), width=2)
                self.draw_label_box(draw, width-55, 105, "灯", 
                                  color=(255, 100, 0), bg_color=(255, 255, 255, 220))
            
            elif view == 'u':  # 顶视图
                # 多盏灯
                lamp_positions = [(width//4, height//3), (width*3//4, height//3), 
                                 (width//2, height*2//3)]
                for i, (lx, ly) in enumerate(lamp_positions):
                    self.draw_lamp_product(img, lx, ly)
                
                # 摄像头
                self.draw_camera_product(img, width//4, height*2//3+50)
                self.draw_camera_product(img, width*3//4, height*2//3+50)
            
            elif view == 'd':  # 底视图
                # 音箱
                self.draw_speaker_product(img, width//3, height//2)
                self.draw_speaker_product(img, width*2//3, height//2)
            
            # 保存
            img.save(output_path, quality=95)
            return True
        
        except Exception as e:
            print(f"处理 {input_path} 时出错: {e}")
            import traceback
            traceback.print_exc()
            return False

def main():
    annotator = SmartHomeAnnotator()
    base_path = Path('/Users/liqi/Desktop/github/360-vr-house-test/src/assets/imgs/living')
    
    print("🏠 开始为客厅添加智能家电标识...\n")
    
    for img_file in sorted(base_path.glob('4_*.jpg')):
        output_path = img_file
        success = annotator.add_annotations_to_living_room(str(img_file), str(output_path))
        
        view_map = {'f': '前视图', 'b': '后视图', 'l': '左视图', 'r': '右视图', 'u': '顶视图', 'd': '底视图'}
        view = img_file.name.split('_')[1][0]
        view_label = view_map.get(view, '未知')
        
        if success:
            print(f"   ✅ {img_file.name} ({view_label})")
        else:
            print(f"   ❌ {img_file.name}")
    
    print("\n" + "="*60)
    print("✨ 完成！已为客厅添加智能家电标识")
    print("="*60)
    print("\n特点：")
    print("  📍 专业的橙色箭头指向")
    print("  📝 清晰的产品名称标签")
    print("  🎨 真实的产品外观绘制")
    print("  ✨ 自然融合的视觉效果")

if __name__ == '__main__':
    main()
