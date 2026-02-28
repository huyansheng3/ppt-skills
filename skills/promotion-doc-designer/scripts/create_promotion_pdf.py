"""
promotion-doc-designer 示例：创建晋升述职报告 PDF

使用 reportlab 库生成符合企业设计规范的演示文档
"""

from reportlab.lib.pagesizes import landscape, A4
from reportlab.lib.units import inch
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import sys
import os

# 16:9 页面尺寸
SLIDE_WIDTH = 10 * inch
SLIDE_HEIGHT = 5.625 * inch

# 品牌色系
BRAND_ORANGE = HexColor('#fc5a1f')
DARK_ORANGE = HexColor('#fc4807')
LIGHT_ORANGE = HexColor('#fca787')
BLUE = HexColor('#3669cd')
DARK_GRAY = HexColor('#434343')
MEDIUM_GRAY = HexColor('#707070')
LIGHT_GRAY = HexColor('#f8f8f8')
WHITE = HexColor('#ffffff')

# 字体大小
FONT_TITLE = 36
FONT_SUBTITLE = 24
FONT_HEADING = 18
FONT_BODY = 12
FONT_CAPTION = 10


class PromotionDocDesigner:
    """晋升文档设计器"""
    
    def __init__(self, filename="promotion_report.pdf"):
        self.filename = filename
        self.c = canvas.Canvas(filename, pagesize=(SLIDE_WIDTH, SLIDE_HEIGHT))
        self.page_num = 0
    
    def add_cover_page(self, title, subtitle, author_info):
        """添加封面页"""
        self.page_num += 1
        c = self.c
        
        # 白色背景
        c.setFillColor(WHITE)
        c.rect(0, 0, SLIDE_WIDTH, SLIDE_HEIGHT, fill=1, stroke=0)
        
        # 顶部装饰条 - 浅橙色渐变效果（简化版）
        c.setFillColor(LIGHT_ORANGE)
        c.rect(0, SLIDE_HEIGHT - 0.3 * inch, SLIDE_WIDTH, 0.3 * inch, fill=1, stroke=0)
        
        # 主标题
        c.setFillColor(BRAND_ORANGE)
        c.setFont("Helvetica-Bold", FONT_TITLE)
        title_width = c.stringWidth(title, "Helvetica-Bold", FONT_TITLE)
        c.drawString((SLIDE_WIDTH - title_width) / 2, SLIDE_HEIGHT * 0.55, title)
        
        # 副标题
        c.setFillColor(MEDIUM_GRAY)
        c.setFont("Helvetica", FONT_SUBTITLE)
        subtitle_width = c.stringWidth(subtitle, "Helvetica", FONT_SUBTITLE)
        c.drawString((SLIDE_WIDTH - subtitle_width) / 2, SLIDE_HEIGHT * 0.42, subtitle)
        
        # 作者信息
        c.setFont("Helvetica", FONT_BODY)
        author_width = c.stringWidth(author_info, "Helvetica", FONT_BODY)
        c.drawString((SLIDE_WIDTH - author_width) / 2, SLIDE_HEIGHT * 0.30, author_info)
        
        c.showPage()
    
    def add_toc_page(self, title, items):
        """添加目录页"""
        self.page_num += 1
        c = self.c
        
        # 白色背景
        c.setFillColor(WHITE)
        c.rect(0, 0, SLIDE_WIDTH, SLIDE_HEIGHT, fill=1, stroke=0)
        
        # 页面标题
        c.setFillColor(BRAND_ORANGE)
        c.setFont("Helvetica-Bold", FONT_SUBTITLE)
        c.drawString(0.8 * inch, SLIDE_HEIGHT - 1 * inch, title)
        
        # 目录项 - 2x2 布局
        x_positions = [1.5 * inch, 5.5 * inch]
        y_positions = [SLIDE_HEIGHT - 2.2 * inch, SLIDE_HEIGHT - 3.8 * inch]
        
        for idx, item in enumerate(items[:4]):  # 最多4个项目
            row = idx // 2
            col = idx % 2
            x = x_positions[col]
            y = y_positions[row]
            
            # 编号
            c.setFillColor(BRAND_ORANGE)
            c.setFont("Helvetica-Bold", FONT_TITLE)
            c.drawString(x, y, str(idx + 1))
            
            # 项目名称
            c.setFillColor(DARK_GRAY)
            c.setFont("Helvetica-Bold", FONT_HEADING)
            c.drawString(x + 0.6 * inch, y + 0.1 * inch, item['name'])
            
            # 描述
            c.setFillColor(MEDIUM_GRAY)
            c.setFont("Helvetica", FONT_CAPTION)
            c.drawString(x + 0.6 * inch, y - 0.15 * inch, item['desc'])
        
        c.showPage()
    
    def add_content_page(self, title, sections):
        """添加内容页（通用）"""
        self.page_num += 1
        c = self.c
        
        # 白色背景
        c.setFillColor(WHITE)
        c.rect(0, 0, SLIDE_WIDTH, SLIDE_HEIGHT, fill=1, stroke=0)
        
        # 页面标题
        c.setFillColor(BRAND_ORANGE)
        c.setFont("Helvetica-Bold", FONT_SUBTITLE)
        c.drawString(0.8 * inch, SLIDE_HEIGHT - 1 * inch, title)
        
        # 内容区域
        y_offset = SLIDE_HEIGHT - 1.8 * inch
        
        for section in sections:
            if section['type'] == 'heading':
                c.setFillColor(DARK_GRAY)
                c.setFont("Helvetica-Bold", FONT_HEADING)
                c.drawString(1 * inch, y_offset, section['content'])
                y_offset -= 0.35 * inch
                
            elif section['type'] == 'text':
                c.setFillColor(MEDIUM_GRAY)
                c.setFont("Helvetica", FONT_BODY)
                c.drawString(1.2 * inch, y_offset, section['content'])
                y_offset -= 0.25 * inch
                
            elif section['type'] == 'bullet':
                c.setFillColor(BRAND_ORANGE)
                c.circle(1.1 * inch, y_offset + 0.05 * inch, 0.03 * inch, fill=1)
                c.setFillColor(MEDIUM_GRAY)
                c.setFont("Helvetica", FONT_BODY)
                c.drawString(1.3 * inch, y_offset, section['content'])
                y_offset -= 0.25 * inch
        
        c.showPage()
    
    def add_metrics_page(self, title, metrics):
        """添加数据指标页"""
        self.page_num += 1
        c = self.c
        
        # 白色背景
        c.setFillColor(WHITE)
        c.rect(0, 0, SLIDE_WIDTH, SLIDE_HEIGHT, fill=1, stroke=0)
        
        # 页面标题
        c.setFillColor(BRAND_ORANGE)
        c.setFont("Helvetica-Bold", FONT_SUBTITLE)
        c.drawString(0.8 * inch, SLIDE_HEIGHT - 1 * inch, title)
        
        # 指标卡片 - 3列布局
        card_width = 2.2 * inch
        card_height = 1.2 * inch
        gap = 0.3 * inch
        start_x = 1 * inch
        start_y = SLIDE_HEIGHT - 2.5 * inch
        
        for idx, metric in enumerate(metrics[:6]):  # 最多6个指标
            row = idx // 3
            col = idx % 3
            x = start_x + col * (card_width + gap)
            y = start_y - row * (card_height + gap)
            
            # 卡片背景
            c.setFillColor(LIGHT_GRAY)
            c.roundRect(x, y, card_width, card_height, 10, fill=1, stroke=0)
            
            # 数值
            c.setFillColor(BRAND_ORANGE)
            c.setFont("Helvetica-Bold", 28)
            value_width = c.stringWidth(metric['value'], "Helvetica-Bold", 28)
            c.drawString(x + (card_width - value_width) / 2, y + 0.65 * inch, metric['value'])
            
            # 描述
            c.setFillColor(MEDIUM_GRAY)
            c.setFont("Helvetica", FONT_CAPTION)
            desc_width = c.stringWidth(metric['desc'], "Helvetica", FONT_CAPTION)
            c.drawString(x + (card_width - desc_width) / 2, y + 0.3 * inch, metric['desc'])
        
        c.showPage()
    
    def add_architecture_page(self, title, layers):
        """添加架构图页"""
        self.page_num += 1
        c = self.c
        
        # 白色背景
        c.setFillColor(WHITE)
        c.rect(0, 0, SLIDE_WIDTH, SLIDE_HEIGHT, fill=1, stroke=0)
        
        # 页面标题
        c.setFillColor(BRAND_ORANGE)
        c.setFont("Helvetica-Bold", FONT_SUBTITLE)
        c.drawString(0.8 * inch, SLIDE_HEIGHT - 1 * inch, title)
        
        # 架构层 - 垂直堆叠
        layer_width = 7 * inch
        layer_height = 0.6 * inch
        gap = 0.2 * inch
        start_x = 1.5 * inch
        start_y = SLIDE_HEIGHT - 1.8 * inch
        
        for idx, layer in enumerate(layers):
            y = start_y - idx * (layer_height + gap)
            
            # 层背景
            c.setFillColor(LIGHT_GRAY)
            c.rect(start_x, y, layer_width, layer_height, fill=1, stroke=0)
            
            # 层名称
            c.setFillColor(DARK_GRAY)
            c.setFont("Helvetica-Bold", FONT_HEADING)
            text_width = c.stringWidth(layer, "Helvetica-Bold", FONT_HEADING)
            c.drawString(start_x + (layer_width - text_width) / 2, y + 0.25 * inch, layer)
            
            # 连接箭头（除了最后一层）
            if idx < len(layers) - 1:
                c.setStrokeColor(MEDIUM_GRAY)
                c.setLineWidth(2)
                arrow_x = start_x + layer_width / 2
                arrow_y_start = y - 0.05 * inch
                arrow_y_end = y - gap + 0.05 * inch
                c.line(arrow_x, arrow_y_start, arrow_x, arrow_y_end)
                # 箭头头部
                c.line(arrow_x, arrow_y_end, arrow_x - 0.1 * inch, arrow_y_end + 0.1 * inch)
                c.line(arrow_x, arrow_y_end, arrow_x + 0.1 * inch, arrow_y_end + 0.1 * inch)
        
        c.showPage()
    
    def save(self):
        """保存 PDF"""
        self.c.save()
        print(f"✅ PDF 已保存: {self.filename}")
        print(f"📄 总页数: {self.page_num}")


def main():
    """示例：创建晋升述职报告"""
    
    # 创建设计器
    designer = PromotionDocDesigner("promotion_report_example.pdf")
    
    # 1. 封面页
    designer.add_cover_page(
        title="秋季述职报告",
        subtitle="2023 年度工作总结与展望",
        author_info="张三 / 技术部前端专家"
    )
    
    # 2. 目录页
    designer.add_toc_page(
        title="目录",
        items=[
            {"name": "个人简介", "desc": "工作经历与专业背景"},
            {"name": "工作成果", "desc": "技术创新与业务成就"},
            {"name": "专业影响力", "desc": "团队建设与技术分享"},
            {"name": "个人发展规划", "desc": "未来方向与目标"}
        ]
    )
    
    # 3. 工作成果 - 指标页
    designer.add_metrics_page(
        title="工作成果 - 技术革新",
        metrics=[
            {"value": "114万行", "desc": "工程代码"},
            {"value": "86.3万行", "desc": "精简 25%"},
            {"value": "400倍", "desc": "Git 仓库体积压缩"},
            {"value": "99.16%", "desc": "本地构建速度提升"},
            {"value": "70.33%", "desc": "线上构建速度提升"},
            {"value": "99.37%", "desc": "新手上手时间缩短"}
        ]
    )
    
    # 4. 系统架构页
    designer.add_architecture_page(
        title="Docs 系统架构",
        layers=[
            "业务层 - 文档/表格/演示",
            "应用层 - 编辑器/协作引擎",
            "服务层 - API/存储/权限",
            "数据层 - 数据库/缓存/文件"
        ]
    )
    
    # 5. 内容页
    designer.add_content_page(
        title="技术革新 - 成果总结",
        sections=[
            {"type": "heading", "content": "背景"},
            {"type": "bullet", "content": "产品体验差 - 功能少，响应慢，数据易丢失"},
            {"type": "bullet", "content": "研发效率低 - 技术栈复杂，学习路线曲折"},
            {"type": "bullet", "content": "技术基建缺失 - 缺乏监控、测试、CI/CD"},
            {"type": "heading", "content": "目标"},
            {"type": "text", "content": "将一起写文档转自研，融合快手基础研发体系"},
            {"type": "heading", "content": "行动"},
            {"type": "bullet", "content": "采用 Webpack + TypeScript + React 技术栈"},
            {"type": "bullet", "content": "使用 babel AST 自动化重构代码"},
            {"type": "bullet", "content": "融合快手基础设施（CI/CD, radar, yoda）"}
        ]
    )
    
    # 保存
    designer.save()


if __name__ == "__main__":
    main()
