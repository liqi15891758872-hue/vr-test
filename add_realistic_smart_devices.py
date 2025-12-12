#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
将真实的智能家电产品集成到客厅图片中
- 基于实际产品特征和外观
- 自然融合到室内场景
"""

from PIL import Image, ImageDraw, ImageFilter
from pathlib import Path
import random

class RealisticSmartDeviceAdder:
    """添加真实风格的智能家电到图片"""
    
    def __init__(self):
        pass
    
    def draw_grill_pattern(self, draw, x, y, width, height, color, spacing=3):
        """绘制网格图案（用于空调、音箱等）"""
        for i in range(x, x + width, spacing):
            draw.line([(i, y), (i, y + height)], fill=color, width=1)
        for i in range(y, y + height, spacing):
            draw.line([(x, i), (x + width, i)], fill=color, width=1)
    
    def draw_ac_unit_realistic(self, img, x, y, width=120, height=65):
        """绘制真实的空调室内机（白色矩形，有出风口纹理）"""
        draw = ImageDraw.Draw(img, 'RGBA')
        
        # 空调主体 - 白色，带浅阴影
        draw.rectangle([(x, y), (x+width, y+height)], 
                      fill=(240, 242, 245), outline=(200, 205, 210), width=2)
        
        # 顶部LED显示区
        draw.rectangle([(x+8, y+5), (x+width-8, y+14)], 
                      fill=(30, 30, 30), outline=(100, 100, 100), width=1)
        
        # 出风口百叶窗纹理 - 竖向
        for i in range(5):
            y_start = y + 20
            y_end = y + height - 8
            x_pos = x + 15 + i * 20
            draw.line([(x_pos, y_start), (x_pos, y_end)], fill=(180, 185, 190), width=2)
        
        # 功能按钮区域
        button_y = y + height - 12
        for i in range(3):
            button_x = x + 15 + i * 35
            draw.ellipse([(button_x, button_y), (button_x+8, button_y+8)], 
                        fill=(180, 185, 190), outline=(150, 155, 160), width=1)
    
    def draw_tv_realistic(self, img, x, y, width=180, height=110):
        """绘制真实电视机（黑边框，蓝屏幕）"""
        draw = ImageDraw.Draw(img, 'RGBA')
        
        # 电视外壳 - 深色金属边框
        draw.rectangle([(x-width//2, y-height//2), (x+width//2, y+height//2)], 
                      fill=(25, 25, 25), outline=(0, 0, 0), width=3)
        
        # 屏幕部分 - 深蓝色显示内容
        screen_x1, screen_y1 = x - width//2 + 12, y - height//2 + 10
        screen_x2, screen_y2 = x + width//2 - 12, y + height//2 - 25
        draw.rectangle([(screen_x1, screen_y1), (screen_x2, screen_y2)], 
                      fill=(15, 25, 45))
        
        # 屏幕内容虚拟显示 - 几条亮线表示画面
        for i in range(6):
            line_y = screen_y1 + 10 + i * 12
            draw.line([(screen_x1+5, line_y), (screen_x2-5, line_y)], 
                     fill=(70, 120, 180), width=1)
        
        # 底座
        base_y = y + height//2 - 20
        draw.rectangle([(x-width//3, base_y), (x+width//3, y+height//2)], 
                      fill=(40, 40, 40), outline=(0, 0, 0), width=1)
        
        # LOGO或品牌标识区域
        draw.rectangle([(x-15, y+height//2-18), (x+15, y+height//2-10)], 
                      fill=(50, 50, 50))
    
    def draw_speaker_realistic(self, img, x, y, width=50, height=75):
        """绘制真实智能音箱（带音圈纹理）"""
        draw = ImageDraw.Draw(img, 'RGBA')
        
        # 音箱外壳 - 深灰色/黑色
        draw.rectangle([(x-width//2, y), (x+width//2, y+height)], 
                      fill=(45, 45, 48), outline=(20, 20, 20), width=2)
        
        # 大扬声器（下部）
        speaker_y = y + 15
        speaker_radius = 15
        
        # 外圆
        draw.ellipse([(x-speaker_radius, speaker_y-speaker_radius), 
                     (x+speaker_radius, speaker_y+speaker_radius)], 
                    fill=(60, 60, 65), outline=(80, 80, 85), width=2)
        
        # 音圈纹理（同心圆）
        for r in range(10, speaker_radius, 3):
            draw.ellipse([(x-r, speaker_y-r), (x+r, speaker_y+r)], 
                        outline=(70, 70, 75), width=1)
        
        # 中心振膜
        draw.ellipse([(x-6, speaker_y-6), (x+6, speaker_y+6)], 
                    fill=(80, 80, 85))
        
        # 顶部LED指示灯 - 蓝色
        draw.ellipse([(x-2, y+2), (x+2, y+6)], 
                    fill=(100, 180, 255), outline=(60, 120, 200), width=1)
    
    def draw_lamp_realistic(self, img, x, y, is_on=True):
        """绘制真实吊灯"""
        draw = ImageDraw.Draw(img, 'RGBA')
        
        # 灯罩 - 白色陶瓷或亚克力材质感
        shade_color = (255, 240, 200) if is_on else (200, 200, 200)
        
        # 灯罩主体
        draw.ellipse([(x-18, y), (x+18, y+30)], 
                    fill=shade_color, outline=(180, 170, 150), width=2)
        
        # 灯罩顶部（吊挂部分）
        draw.rectangle([(x-12, y-5), (x+12, y)], 
                      fill=(120, 120, 120), outline=(80, 80, 80), width=1)
        
        # 吊线
        draw.line([(x, y-5), (x, y-25)], fill=(150, 150, 150), width=2)
        
        if is_on:
            # 光源 - 黄色光晕
            draw.ellipse([(x-20, y-8), (x+20, y+32)], 
                        outline=(255, 220, 150), width=2)
            # 底部光散射效果
            draw.ellipse([(x-25, y+25), (x+25, y+40)], 
                        outline=(255, 240, 200, 100), width=1)
    
    def draw_camera_realistic(self, img, x, y, size=28):
        """绘制真实监控摄像头"""
        draw = ImageDraw.Draw(img, 'RGBA')
        
        # 摄像头底座 - 白色或金属色
        base_size = size
        draw.rectangle([(x-base_size//2, y-base_size//2), 
                       (x+base_size//2, y+base_size//2)], 
                      fill=(220, 220, 220), outline=(150, 150, 150), width=1)
        
        # 镜头部分 - 突出
        lens_x = x
        lens_y = y - size//3
        lens_size = 12
        
        # 镜头外圈
        draw.ellipse([(lens_x-lens_size, lens_y-lens_size), 
                     (lens_x+lens_size, lens_y+lens_size)], 
                    fill=(40, 40, 40), outline=(20, 20, 20), width=2)
        
        # 镜头反光
        draw.ellipse([(lens_x-6, lens_y-6), (lens_x+2, lens_y+2)], 
                    fill=(120, 160, 200), outline=(80, 100, 150), width=1)
        
        # 状态指示灯（红色）
        draw.ellipse([(x+base_size//2-8, y-base_size//2+5), 
                     (x+base_size//2-2, y-base_size//2+11)], 
                    fill=(255, 60, 60), outline=(200, 40, 40), width=1)
    
    def draw_smart_curtain_rail(self, img, x, y, width=200):
        """绘制智能窗帘轨道"""
        draw = ImageDraw.Draw(img, 'RGBA')
        
        # 轨道 - 浅银色
        draw.rectangle([(x, y), (x+width, y+6)], 
                      fill=(200, 200, 210), outline=(150, 150, 160), width=1)
        
        # 轨道内的小齿轮/滑轮
        for i in range(0, width, 30):
            draw.ellipse([(x+i, y+1), (x+i+4, y+5)], 
                        fill=(150, 150, 160))
        
        # 电机部分（左端）
        draw.rectangle([(x-20, y-8), (x, y+14)], 
                      fill=(80, 80, 80), outline=(40, 40, 40), width=1)
    
    def draw_device_shadow(self, img, x, y, width, height):
        """在设备下方添加阴影效果"""
        # 使用半透明的深色作为阴影
        shadow_color = (0, 0, 0, 60)  # 半透明黑色
        draw = ImageDraw.Draw(img, 'RGBA')
        draw.rectangle([(x, y+height+2), (x+width, y+height+8)], 
                      fill=shadow_color)
    
    def add_devices_to_living_room(self, input_path):
        """给客厅各视角添加真实的智能家电"""
        try:
            img = Image.open(input_path).convert('RGBA')
            width, height = img.size
            view = input_path.split('/')[-1].split('_')[1][0]
            
            # 根据视角添加不同的设备
            if view == 'f':  # 前视图 - 主要视角
                # 左上角：壁挂空调（最常见）
                self.draw_ac_unit_realistic(img, 50, 70, 120, 65)
                self.draw_device_shadow(img, 50, 135, 120, 65)
                
                # 右侧电视墙 - 大电视机
                self.draw_tv_realistic(img, width-140, height-180, 180, 110)
                
                # 中上方：吊灯（客厅主灯）
                self.draw_lamp_realistic(img, width//2, 80, is_on=True)
                
                # 右上角：监控摄像头
                self.draw_camera_realistic(img, width-60, 120, size=28)
                
                # 左下角：智能音箱
                self.draw_speaker_realistic(img, 70, height-100, 50, 75)
            
            elif view == 'b':  # 后视图
                # 后墙上的空调
                self.draw_ac_unit_realistic(img, 40, 80, 115, 60)
                
                # 后顶部吊灯
                self.draw_lamp_realistic(img, width-80, 100, is_on=True)
                
                # 后墙摄像头
                self.draw_camera_realistic(img, width//2, 200, size=26)
            
            elif view == 'l':  # 左视图
                # 左墙空调
                self.draw_ac_unit_realistic(img, width-130, 85, 110, 60)
                
                # 左侧灯
                self.draw_lamp_realistic(img, 90, 110, is_on=True)
                
                # 左墙摄像头
                self.draw_camera_realistic(img, width-90, 210, size=26)
            
            elif view == 'r':  # 右视图
                # 右墙空调
                self.draw_ac_unit_realistic(img, 90, 95, 115, 62)
                
                # 右侧灯
                self.draw_lamp_realistic(img, width-110, 120, is_on=True)
                
                # 右侧音箱
                self.draw_speaker_realistic(img, 70, height-95, 50, 75)
            
            elif view == 'u':  # 顶视图（天花板）
                # 天花板多盏筒灯
                light_positions = [
                    (width//4, height//3),
                    (width*3//4, height//3),
                    (width//2, height*2//3)
                ]
                for lx, ly in light_positions:
                    self.draw_lamp_realistic(img, lx, ly, is_on=True)
                
                # 顶部摄像头
                self.draw_camera_realistic(img, width//4, height*2//3, size=24)
                self.draw_camera_realistic(img, width*3//4, height*2//3, size=24)
            
            elif view == 'd':  # 下视图（地板）
                # 地面上的音箱
                self.draw_speaker_realistic(img, width//3, height//2, 50, 75)
                self.draw_speaker_realistic(img, width*2//3, height//2, 50, 75)
            
            # 保存
            img_rgb = img.convert('RGB')
            img_rgb.save(input_path, quality=95)
            return True
        
        except Exception as e:
            print(f"处理 {input_path} 时出错: {e}")
            import traceback
            traceback.print_exc()
            return False

def main():
    adder = RealisticSmartDeviceAdder()
    base_path = Path('/Users/liqi/Desktop/github/360-vr-house-test/src/assets/imgs/living')
    
    print("🏠 开始为客厅添加真实的智能家电...\n")
    
    for img_file in sorted(base_path.glob('4_*.jpg')):
        success = adder.add_devices_to_living_room(str(img_file))
        
        view_map = {'f': '前视图', 'b': '后视图', 'l': '左视图', 'r': '右视图', 'u': '顶视图', 'd': '底视图'}
        view = img_file.name.split('_')[1][0]
        view_label = view_map.get(view, '未知')
        
        if success:
            print(f"   ✅ {img_file.name} ({view_label})")
        else:
            print(f"   ❌ {img_file.name}")
    
    print("\n" + "="*60)
    print("✨ 完成！已为客厅添加真实风格的智能家电")
    print("="*60)
    print("\n添加的设备（基于真实产品特征）：")
    print("  ❄️  壁挂式空调 - 真实的白色外壳、出风口纹理")
    print("  📺 电视 - 黑色边框、深蓝屏幕、真实底座")
    print("  💡 吊灯 - 带光晕效果的真实灯具")
    print("  🔊 智能音箱 - 带音圈纹理的扬声器")
    print("  📷 监控摄像头 - 镜头反光、指示灯")
    print("\n设备特点：")
    print("  • 真实的产品外观和颜色")
    print("  • 细节纹理（音圈、出风口、LED）")
    print("  • 阴影效果增强立体感")
    print("  • 自然融合到原始场景中")

if __name__ == '__main__':
    main()
