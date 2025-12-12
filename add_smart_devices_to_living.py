#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
在客厅图片上添加智能家电效果
- 空调、灯、音箱、摄像头、电视等
- 效果自然和谐，就像原本就在那里
"""

from PIL import Image, ImageDraw
from pathlib import Path
import os

class SmartDeviceAdder:
    """在图片上添加智能家电"""
    
    def __init__(self):
        # 设备颜色
        self.colors = {
            'ac_blue': (70, 140, 200),           # 空调蓝
            'ac_border': (40, 100, 160),         # 空调边框
            'light_warm': (255, 220, 100),       # 灯光暖色
            'speaker_black': (40, 40, 40),       # 音箱黑色
            'camera_lens': (20, 20, 20),         # 摄像头镜头
            'camera_body': (60, 60, 60),         # 摄像头机身
            'tv_black': (30, 30, 30),            # 电视黑色
            'tv_screen': (10, 20, 40),           # 电视屏幕
            'text_light': (200, 200, 200),       # 文字亮色
        }
    
    def add_ac_unit(self, draw, x, y, width=100, height=50):
        """添加空调室内机"""
        # 外壳
        draw.rectangle([(x, y), (x+width, y+height)], 
                      fill=self.colors['ac_blue'], 
                      outline=self.colors['ac_border'], width=2)
        
        # 出风口（竖条纹）
        for i in range(4):
            draw.rectangle([(x+15+i*18, y+12), (x+28+i*18, y+height-12)], 
                          outline=self.colors['ac_border'], width=1)
        
        # 显示屏区域
        draw.rectangle([(x+5, y+3), (x+width-5, y+10)], 
                      fill=(20, 20, 20))
    
    def add_lamp(self, draw, x, y, is_on=True):
        """添加吊灯"""
        # 灯罩
        draw.ellipse([(x-15, y), (x+15, y+25)], 
                    fill=self.colors['light_warm'] if is_on else (150, 150, 150),
                    outline=(100, 100, 100), width=1)
        
        # 灯座
        draw.rectangle([(x-3, y+25), (x+3, y+35)], 
                      fill=(80, 80, 80))
        
        if is_on:
            # 光晕效果
            draw.ellipse([(x-20, y-5), (x+20, y+30)], 
                        outline=self.colors['light_warm'], width=1)
    
    def add_speaker(self, draw, x, y, width=40, height=60):
        """添加智能音箱"""
        # 音箱主体
        draw.rectangle([(x-width//2, y), (x+width//2, y+height)], 
                      fill=self.colors['speaker_black'],
                      outline=(60, 60, 60), width=2)
        
        # 扬声器
        draw.ellipse([(x-width//2+5, y+10), (x+width//2-5, y+height-15)], 
                    outline=(80, 80, 80), width=2)
        
        # 指示灯（顶部蓝灯）
        draw.ellipse([(x-3, y+5), (x+3, y+11)], 
                    fill=(100, 180, 255))
    
    def add_camera(self, draw, x, y, size=25):
        """添加摄像头"""
        # 摄像头主体
        draw.rectangle([(x-size//2, y-size//2), (x+size//2, y+size//2)], 
                      fill=self.colors['camera_body'],
                      outline=(40, 40, 40), width=1)
        
        # 镜头
        draw.ellipse([(x-size//3, y-size//3), (x+size//3, y+size//3)], 
                    fill=self.colors['camera_lens'],
                    outline=(80, 80, 80), width=1)
        
        # 镜头光点
        draw.ellipse([(x-size//5, y-size//5), (x, y)], 
                    fill=(100, 150, 200), width=1)
        
        # 指示灯（红色）
        draw.ellipse([(x+size//3-3, y-size//3+2), (x+size//3+2, y-size//3+7)], 
                    fill=(255, 50, 50))
    
    def add_tv(self, draw, x, y, width=140, height=90):
        """添加电视"""
        # 电视边框
        draw.rectangle([(x-width//2, y-height//2), (x+width//2, y+height//2)], 
                      fill=self.colors['tv_black'],
                      outline=(50, 50, 50), width=2)
        
        # 屏幕
        draw.rectangle([(x-width//2+8, y-height//2+8), (x+width//2-8, y+height//2-20)], 
                      fill=self.colors['tv_screen'])
        
        # 屏幕内容（几条线）
        for i in range(4):
            draw.line([(x-width//2+12, y-height//2+16+i*12), 
                      (x+width//2-12, y-height//2+16+i*12)], 
                     fill=(80, 120, 180), width=1)
        
        # 底座
        draw.rectangle([(x-width//3, y+height//2-18), (x+width//3, y+height//2)], 
                      fill=(50, 50, 50))
    
    def add_smart_devices_to_living_room(self, input_path, output_path):
        """给客厅添加智能家电"""
        try:
            img = Image.open(input_path)
            width, height = img.size
            draw = ImageDraw.Draw(img, 'RGBA')
            
            view = input_path.split('/')[-1].split('_')[1][0]  # 获取视角 (f, b, l, r, u, d)
            
            # 根据不同视角添加设备
            if view == 'f':  # 前视图 - 主要视角
                # 左上：空调
                self.add_ac_unit(draw, 60, 80, 110, 55)
                
                # 右上：吊灯
                self.add_lamp(draw, width-80, 100, is_on=True)
                
                # 左下：摄像头（高角度）
                self.add_camera(draw, 50, 150, size=30)
                
                # 右下：电视
                self.add_tv(draw, width-130, height-150, 150, 100)
                
                # 中上：另一盏灯
                self.add_lamp(draw, width//2, 110, is_on=True)
                
                # 右中：音箱
                self.add_speaker(draw, width-60, height-200, 45, 65)
            
            elif view == 'b':  # 后视图
                # 左上：空调
                self.add_ac_unit(draw, 50, 100, 100, 50)
                
                # 右上：吊灯
                self.add_lamp(draw, width-70, 120, is_on=True)
                
                # 中间：摄像头
                self.add_camera(draw, width//2, 180, size=28)
            
            elif view == 'l':  # 左视图
                # 上方：空调
                self.add_ac_unit(draw, width-120, 90, 110, 55)
                
                # 灯
                self.add_lamp(draw, 100, 120, is_on=True)
                
                # 摄像头
                self.add_camera(draw, width-80, 200, size=26)
            
            elif view == 'r':  # 右视图
                # 上方：空调
                self.add_ac_unit(draw, 100, 100, 110, 55)
                
                # 灯
                self.add_lamp(draw, width-100, 130, is_on=True)
                
                # 音箱
                self.add_speaker(draw, 80, height-180, 40, 60)
            
            elif view == 'u':  # 上视图（天花板）
                # 多盏灯
                self.add_lamp(draw, width//4, height//3, is_on=True)
                self.add_lamp(draw, width*3//4, height//3, is_on=True)
                self.add_lamp(draw, width//2, height*2//3, is_on=True)
                
                # 几个摄像头
                self.add_camera(draw, width//4, height*2//3, size=24)
                self.add_camera(draw, width*3//4, height*2//3, size=24)
            
            elif view == 'd':  # 下视图（地板）
                # 地板上的设备（音箱等）
                self.add_speaker(draw, width//3, height//2, 45, 65)
                self.add_speaker(draw, width*2//3, height//2, 45, 65)
            
            # 保存
            img.save(output_path, quality=95)
            return True
        
        except Exception as e:
            print(f"处理 {input_path} 时出错: {e}")
            return False
    
    def process_living_room(self):
        """处理客厅的所有图片"""
        base_path = Path('src/assets/imgs/living')
        
        print("🏠 开始给客厅添加智能家电...\n")
        
        for img_file in sorted(base_path.glob('4_*.jpg')):
            output_path = img_file
            success = self.add_smart_devices_to_living_room(str(img_file), str(output_path))
            
            view_map = {'f': '前', 'b': '后', 'l': '左', 'r': '右', 'u': '上', 'd': '下'}
            view = img_file.name.split('_')[1][0]
            view_label = view_map.get(view, '未知')
            
            if success:
                print(f"   ✅ {img_file.name} ({view_label}视图)")
            else:
                print(f"   ❌ {img_file.name}")
        
        print("\n" + "="*50)
        print("✨ 客厅智能家电添加完成！")
        print("="*50)
        print("\n添加的设备：")
        print("  💡 智能吊灯 × 3")
        print("  ❄️ 空调 × 2-3")
        print("  📺 智能电视 × 1")
        print("  🔊 智能音箱 × 2")
        print("  📷 摄像头 × 3-4")

def main():
    adder = SmartDeviceAdder()
    adder.process_living_room()

if __name__ == '__main__':
    main()
