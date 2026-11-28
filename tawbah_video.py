"""
فيديو التوبة - Manim Production Script
========================================
تشغيل: manim -pqh tawbah_video.py TawbahVideo
متطلبات: manim (pip install manim)، خط عربي (Amiri/Scheherazade)
"""

from manim import *
import numpy as np

# ===================== CONFIG =====================
config.frame_rate = 30
config.pixel_width = 1920
config.pixel_height = 1080
config.background_color = "#0D0D0D"

# ألوان الباليت
GOLD = "#D4A843"
GOLD_LIGHT = "#E8C56D"
RED_DARK = "#8B1A1A"
RED_WARN = "#C0392B"
GREEN = "#2D6B2D"
BLUE = "#2A4A6B"
GRAY = "#3A3A3A"
TEXT = "#F5F0E8"
TEXT_DIM = "#B8AE9E"
WHITE = "#FFFFFF"

# خطوط عربية (تأكد من تثبيتها)
ARABIC_FONT = "Amiri"  # أو "Scheherazade New" أو "Noto Naskh Arabic"
QURAN_FONT = "Amiri Quran"
MONO_FONT = "JetBrains Mono"

# ===================== HELPER FUNCTIONS =====================
def arabic_text(text, font=ARABIC_FONT, **kwargs):
    """نص عربي مع دعم RTL"""
    return Text(text, font=font, language="ar", **kwargs)

def quran_verse(text, **kwargs):
    """آية قرآنية بخط قرآن"""
    return arabic_text(text, font=QURAN_FONT, **kwargs)

def create_stickman(scale=1.0, color=WHITE):
    """إنشاء عصا إنسان (Stickman) كـ VGroup"""
    parts = VGroup()
    # رأس
    head = Circle(radius=0.35*scale, color=color, stroke_width=3*scale)
    head.move_to(UP * 1.2 * scale)
    # جسم
    body = Line(UP * 0.85 * scale, DOWN * 0.3 * scale, color=color, stroke_width=3*scale)
    # ذراعان
    left_arm = Line(UP * 0.7 * scale, LEFT * 0.7 * scale + UP * 0.1 * scale, color=color, stroke_width=3*scale)
    right_arm = Line(UP * 0.7 * scale, RIGHT * 0.7 * scale + UP * 0.1 * scale, color=color, stroke_width=3*scale)
    # رجلان
    left_leg = Line(DOWN * 0.3 * scale, LEFT * 0.35 * scale + DOWN * 1.1 * scale, color=color, stroke_width=3*scale)
    right_leg = Line(DOWN * 0.3 * scale, RIGHT * 0.35 * scale + DOWN * 1.1 * scale, color=color, stroke_width=3*scale)
    parts.add(head, body, left_arm, right_arm, left_leg, right_leg)
    return parts

def stickman_set_pose(stickman, pose_name, **kwargs):
    """تغيير وضعية الستِكمان"""
    head, body, l_arm, r_arm, l_leg, r_leg = stickman
    scale = kwargs.get('scale', 1.0)

    if pose_name == "idle":
        l_arm.put_start_and_end_on(UP * 0.7 * scale, LEFT * 0.7 * scale + UP * 0.1 * scale)
        r_arm.put_start_and_end_on(UP * 0.7 * scale, RIGHT * 0.7 * scale + UP * 0.1 * scale)
        l_leg.put_start_and_end_on(DOWN * 0.3 * scale, LEFT * 0.35 * scale + DOWN * 1.1 * scale)
        r_leg.put_start_and_end_on(DOWN * 0.3 * scale, RIGHT * 0.35 * scale + DOWN * 1.1 * scale)
    elif pose_name == "walk_1":
        l_arm.put_start_and_end_on(UP * 0.7 * scale, LEFT * 0.8 * scale + DOWN * 0.1 * scale)
        r_arm.put_start_and_end_on(UP * 0.7 * scale, RIGHT * 0.5 * scale + UP * 0.3 * scale)
        l_leg.put_start_and_end_on(DOWN * 0.3 * scale, LEFT * 0.5 * scale + DOWN * 1.0 * scale)
        r_leg.put_start_and_end_on(DOWN * 0.3 * scale, RIGHT * 0.2 * scale + DOWN * 1.2 * scale)
    elif pose_name == "walk_2":
        l_arm.put_start_and_end_on(UP * 0.7 * scale, LEFT * 0.5 * scale + UP * 0.3 * scale)
        r_arm.put_start_and_end_on(UP * 0.7 * scale, RIGHT * 0.8 * scale + DOWN * 0.1 * scale)
        l_leg.put_start_and_end_on(DOWN * 0.3 * scale, LEFT * 0.2 * scale + DOWN * 1.2 * scale)
        r_leg.put_start_and_end_on(DOWN * 0.3 * scale, RIGHT * 0.5 * scale + DOWN * 1.0 * scale)
    elif pose_name == "fall":
        l_arm.put_start_and_end_on(UP * 0.7 * scale, LEFT * 0.9 * scale + DOWN * 0.5 * scale)
        r_arm.put_start_and_end_on(UP * 0.7 * scale, RIGHT * 0.9 * scale + DOWN * 0.5 * scale)
        l_leg.put_start_and_end_on(DOWN * 0.3 * scale, LEFT * 0.6 * scale + DOWN * 1.0 * scale)
        r_leg.put_start_and_end_on(DOWN * 0.3 * scale, RIGHT * 0.6 * scale + DOWN * 1.0 * scale)
        body.rotate(-0.3 * scale, about_point=body.get_start())
    elif pose_name == "regret":
        l_arm.put_start_and_end_on(UP * 0.7 * scale, LEFT * 0.3 * scale + DOWN * 0.2 * scale)
        r_arm.put_start_and_end_on(UP * 0.7 * scale, RIGHT * 0.3 * scale + DOWN * 0.2 * scale)
        l_leg.put_start_and_end_on(DOWN * 0.3 * scale, LEFT * 0.35 * scale + DOWN * 1.1 * scale)
        r_leg.put_start_and_end_on(DOWN * 0.3 * scale, RIGHT * 0.35 * scale + DOWN * 1.1 * scale)
        body.rotate(-0.15 * scale, about_point=body.get_start())
    elif pose_name == "dua":
        l_arm.put_start_and_end_on(UP * 0.7 * scale, LEFT * 0.5 * scale + UP * 1.0 * scale)
        r_arm.put_start_and_end_on(UP * 0.7 * scale, RIGHT * 0.5 * scale + UP * 1.0 * scale)
        l_leg.put_start_and_end_on(DOWN * 0.3 * scale, LEFT * 0.35 * scale + DOWN * 1.1 * scale)
        r_leg.put_start_and_end_on(DOWN * 0.3 * scale, RIGHT * 0.35 * scale + DOWN * 1.1 * scale)
    elif pose_name == "pray_stand":
        l_arm.put_start_and_end_on(UP * 0.7 * scale, LEFT * 0.4 * scale + UP * 0.2 * scale)
        r_arm.put_start_and_end_on(UP * 0.7 * scale, RIGHT * 0.4 * scale + UP * 0.2 * scale)
        l_leg.put_start_and_end_on(DOWN * 0.3 * scale, LEFT * 0.35 * scale + DOWN * 1.1 * scale)
        r_leg.put_start_and_end_on(DOWN * 0.3 * scale, RIGHT * 0.35 * scale + DOWN * 1.1 * scale)
    elif pose_name == "pray_bow":
        l_arm.put_start_and_end_on(UP * 0.7 * scale, LEFT * 0.6 * scale + DOWN * 0.1 * scale)
        r_arm.put_start_and_end_on(UP * 0.7 * scale, RIGHT * 0.6 * scale + DOWN * 0.1 * scale)
        l_leg.put_start_and_end_on(DOWN * 0.3 * scale, LEFT * 0.35 * scale + DOWN * 1.1 * scale)
        r_leg.put_start_and_end_on(DOWN * 0.3 * scale, RIGHT * 0.35 * scale + DOWN * 1.1 * scale)
        body.rotate(-0.8 * scale, about_point=body.get_start())
    elif pose_name == "pray_sujood":
        l_arm.put_start_and_end_on(UP * 0.2 * scale, LEFT * 0.3 * scale + UP * 0.1 * scale)
        r_arm.put_start_and_end_on(UP * 0.2 * scale, RIGHT * 0.3 * scale + UP * 0.1 * scale)
        l_leg.put_start_and_end_on(DOWN * 0.3 * scale, LEFT * 0.35 * scale + DOWN * 0.8 * scale)
        r_leg.put_start_and_end_on(DOWN * 0.3 * scale, RIGHT * 0.35 * scale + DOWN * 0.8 * scale)
        body.rotate(-1.5 * scale, about_point=body.get_start())
        head.move_to(UP * 0.2 * scale + LEFT * 0.1 * scale)
    elif pose_name == "charity":
        l_arm.put_start_and_end_on(UP * 0.7 * scale, LEFT * 0.9 * scale + DOWN * 0.2 * scale)
        r_arm.put_start_and_end_on(UP * 0.7 * scale, RIGHT * 0.3 * scale + UP * 0.1 * scale)
        l_leg.put_start_and_end_on(DOWN * 0.3 * scale, LEFT * 0.35 * scale + DOWN * 1.1 * scale)
        r_leg.put_start_and_end_on(DOWN * 0.3 * scale, RIGHT * 0.35 * scale + DOWN * 1.1 * scale)
    elif pose_name == "dhikr":
        l_arm.put_start_and_end_on(UP * 0.7 * scale, LEFT * 0.4 * scale + UP * 0.0 * scale)
        r_arm.put_start_and_end_on(UP * 0.7 * scale, RIGHT * 0.7 * scale + UP * 0.3 * scale)
        l_leg.put_start_and_end_on(DOWN * 0.3 * scale, LEFT * 0.35 * scale + DOWN * 1.1 * scale)
        r_leg.put_start_and_end_on(DOWN * 0.3 * scale, RIGHT * 0.35 * scale + DOWN * 1.1 * scale)
    elif pose_name == "gray_idle":
        l_arm.put_start_and_end_on(UP * 0.7 * scale, LEFT * 0.7 * scale + UP * 0.1 * scale)
        r_arm.put_start_and_end_on(UP * 0.7 * scale, RIGHT * 0.7 * scale + UP * 0.1 * scale)
        l_leg.put_start_and_end_on(DOWN * 0.3 * scale, LEFT * 0.35 * scale + DOWN * 1.1 * scale)
        r_leg.put_start_and_end_on(DOWN * 0.3 * scale, RIGHT * 0.35 * scale + DOWN * 1.1 * scale)
        body.rotate(-0.1 * scale, about_point=body.get_start())
    elif pose_name == "final_stand":
        l_arm.put_start_and_end_on(UP * 0.7 * scale, LEFT * 0.5 * scale + UP * 0.2 * scale)
        r_arm.put_start_and_end_on(UP * 0.7 * scale, RIGHT * 0.5 * scale + UP * 0.2 * scale)
        l_leg.put_start_and_end_on(DOWN * 0.3 * scale, LEFT * 0.35 * scale + DOWN * 1.1 * scale)
        r_leg.put_start_and_end_on(DOWN * 0.3 * scale, RIGHT * 0.35 * scale + DOWN * 1.1 * scale)
        head.move_to(UP * 1.2 * scale)

def create_sin_icons():
    """أيقونات الكبائر: خمر، مال، قلب مكسور"""
    icons = VGroup()
    # زجاجة
    bottle = VGroup(
        Rectangle(width=0.3, height=0.6, color=RED_WARN, stroke_width=2),
        Rectangle(width=0.15, height=0.2, color=RED_WARN, stroke_width=2).move_to(UP * 0.4)
    )
    # كيس مال
    bag = VGroup(
        Circle(radius=0.25, color=GOLD, stroke_width=2),
        Text("$", font=MONO_FONT, font_size=24, color=GOLD).move_to(ORIGIN)
    )
    # قلب مكسور
    heart = VGroup(
        Text("♥", font_size=36, color=RED_WARN).move_to(LEFT * 0.15),
        Text("♥", font_size=36, color=RED_WARN).move_to(RIGHT * 0.15),
        Line(LEFT * 0.3, RIGHT * 0.3, color=RED_WARN, stroke_width=3)
    )
    icons.add(bottle, bag, heart)
    icons.arrange(RIGHT, buff=0.8)
    return icons

def create_god_rays(center, num_rays=12, length=3, color=GOLD, opacity=0.3):
    """أشعة نور (God rays)"""
    rays = VGroup()
    for i in range(num_rays):
        angle = i * TAU / num_rays
        ray = Line(center, center + length * np.array([np.cos(angle), np.sin(angle), 0]),
                   color=color, stroke_width=1, stroke_opacity=opacity)
        rays.add(ray)
    return rays

def create_particles(center, count=20, radius=1.5, color=GOLD):
    """جسيمات متحركة"""
    particles = VGroup()
    for i in range(count):
        angle = np.random.random() * TAU
        r = np.random.random() * radius
        pos = center + r * np.array([np.cos(angle), np.sin(angle), 0])
        dot = Dot(pos, radius=0.03, color=color, fill_opacity=0.8)
        particles.add(dot)
    return particles

def typewriter_text(text_mobj, duration=2):
    """أنيميشن كتابة حرف بحرف"""
    return Succession(*[
        Write(char, run_time=duration/len(text_mobj))
        for char in text_mobj
    ])

# ===================== MAIN SCENE =====================
class TawbahVideo(Scene):
    def construct(self):
        # إعداد الكاميرا
        self.camera.frame.save_state()

        # ========== Shot 1: Title Reveal (3s) ==========
        title = arabic_text("هل كل المذنبين متساوون عند الله؟", font_size=72, color=GOLD, weight=BOLD)
        subtitle = arabic_text("مراتب الناس في الإسلام مع الذنوب والتوبة", font_size=42, color=TEXT_DIM)
        subtitle.next_to(title, DOWN, buff=0.5)

        self.play(FadeIn(title, shift=UP*0.5, scale=1.2), run_time=1.5, rate_func=rate_functions.ease_out_quad)
        self.play(FadeIn(subtitle, shift=UP*0.3), run_time=1)
        self.wait(0.5)
        self.play(FadeOut(title), FadeOut(subtitle), run_time=0.5)

        # ========== Shot 2: Questions Fall (5s) ==========
        questions = VGroup(
            arabic_text("هل كل من يرتكب ذنباً سواء؟", font_size=48, color=TEXT),
            arabic_text("هل من زنى مرة كمن قتل؟", font_size=48, color=TEXT),
            arabic_text("ومن تاب كمن أصر؟", font_size=48, color=TEXT),
            arabic_text("ما مصير من مات على الشرك؟", font_size=48, color=RED_WARN),
        ).arrange(DOWN, buff=0.6)

        stickman = create_stickman(1.2, TEXT)
        stickman.move_to(DOWN * 1.5)

        self.play(FadeIn(stickman), run_time=0.5)

        for i, q in enumerate(questions):
            q.move_to(UP * 3)
            self.play(
                q.animate.move_to(UP * (1 - i * 1.2)).set_opacity(1),
                run_time=0.8, rate_func=rate_functions.ease_out_bounce
            )
            self.play(stickman.animate.rotate(0.1).rotate(-0.2).rotate(0.1), run_time=0.2)
            self.wait(0.2)

        self.wait(0.5)
        self.play(FadeOut(questions), run_time=0.5)

        # ========== Shot 3: Warning Text (5s) ==========
        warning_box = RoundedRectangle(width=16, height=3, corner_radius=0.3,
                                        color=RED_WARN, stroke_width=3, fill_opacity=0.1, fill_color=RED_DARK)
        warning_text = arabic_text("⚠️ تنبيه: هذا الفيديو يشرح حالات الناس مع الذنوب والتوبة وفق العقيدة الإسلامية، ولا نحكم على مصير أحد بعينه — الحكم لله وحده.",
                                   font_size=32, color=TEXT, line_spacing=1.2)
        warning_text.move_to(warning_box.get_center())
        warning_group = VGroup(warning_box, warning_text)

        self.play(FadeIn(warning_box, scale=1.1), run_time=0.5)
        self.play(Write(warning_text), run_time=3)
        self.wait(1.5)
        self.play(FadeOut(warning_group), run_time=0.5)

        # ========== SECTION 1: الحالة 1 - المصر (0:35 - 1:15) ==========
        # Shot 5: Walking Confident (5s)
        section_title = arabic_text("الحالة 1: المصرّ على الكبائر دون توبة", font_size=48, color=RED_WARN, weight=BOLD)
        section_title.to_edge(UP, buff=0.5)
        self.play(Write(section_title), run_time=1)

        stickman1 = create_stickman(1.5, TEXT)
        stickman1.move_to(LEFT * 4 + DOWN * 1)

        # خلفية parallax
        bg_layers = VGroup()
        for i in range(3):
            layer = Rectangle(width=30, height=10, color=GRAY, fill_opacity=0.1 - i*0.03, stroke_width=0)
            layer.move_to(DOWN * 2 + RIGHT * (i * 2))
            bg_layers.add(layer)

        self.add(bg_layers, stickman1)

        # مشي مع parallax
        for cycle in range(5):
            stickman_set_pose(stickman1, "walk_1", scale=1.5)
            self.play(
                stickman1.animate.shift(RIGHT * 1.2),
                *[layer.animate.shift(LEFT * (0.3 + i * 0.15)) for i, layer in enumerate(bg_layers)],
                run_time=0.4, rate_func=linear
            )
            stickman_set_pose(stickman1, "walk_2", scale=1.5)
            self.play(
                stickman1.animate.shift(RIGHT * 1.2),
                *[layer.animate.shift(LEFT * (0.3 + i * 0.15)) for i, layer in enumerate(bg_layers)],
                run_time=0.4, rate_func=linear
            )

        stickman_set_pose(stickman1, "idle", scale=1.5)
        self.wait(0.2)

        # Shot 6: Sin Icons (4s)
        sin_icons = create_sin_icons()
        sin_icons.scale(1.5).next_to(stickman1, UP, buff=1.5)

        for i, icon in enumerate(sin_icons):
            icon.move_to(stickman1.get_top() + UP * 2)
            self.play(
                icon.animate.move_to(sin_icons[i].get_center()),
                run_time=0.5, rate_func=rate_functions.ease_out_back
            )
            self.wait(0.15)

        # Shot 7: Red Aura Pulse (3s)
        aura = Circle(radius=2, color=RED_WARN, stroke_width=3, stroke_opacity=0.3)
        aura.move_to(stickman1.get_center())

        for _ in range(3):
            self.play(
                aura.animate.scale(1.15).set_stroke(opacity=0.5),
                run_time=0.5, rate_func=rate_functions.there_and_back
            )

        # Shot 8: Verse Nisa:14 (6s)
        verse1 = quran_verse("﴿وَمَن يَعْصِ اللَّهَ وَرَسُولَهُ وَيَتَعَدَّ حُدُودَهُ يُدْخِلْهُ نَاراً خَالِداً فِيهَا وَلَهُ عَذَابٌ مُّهِينٌ﴾", font_size=36, color=TEXT)
        verse_ref = arabic_text("[النساء: 14]", font_size=28, color=GOLD)
        verse_ref.next_to(verse1, DOWN, buff=0.3)
        verse_group = VGroup(verse1, verse_ref).move_to(ORIGIN)

        self.play(FadeOut(section_title), FadeOut(bg_layers), FadeOut(sin_icons), FadeOut(aura), run_time=0.5)
        self.play(Write(verse_group), run_time=4)
        self.wait(2)

        # Shot 9: Commentary (4s)
        commentary1 = arabic_text("تحت مشيئة الله: إن شاء عذبه، وإن شاء غفر له — لكنْ بغير توبة، فالأصل الوعيد.",
                                  font_size=36, color=TEXT_DIM, line_spacing=1.3)
        commentary1.move_to(DOWN * 2.5)

        self.play(FadeOut(verse_group), run_time=0.5)
        self.play(Write(commentary1), run_time=2)
        self.wait(2)
        self.play(FadeOut(commentary1), FadeOut(stickman1), run_time=0.5)

        # ========== SECTION 2: الحالة 2 - التائب (1:15 - 2:05) ==========
        section_title2 = arabic_text("الحالة 2: التائب توبةً صحيحة", font_size=48, color=GOLD, weight=BOLD)
        section_title2.to_edge(UP, buff=0.5)
        self.play(Write(section_title2), run_time=1)

        stickman2 = create_stickman(1.5, TEXT)
        stickman2.move_to(ORIGIN)
        self.play(FadeIn(stickman2), run_time=0.5)

        # Shot 10: The Fall (4s)
        stickman_set_pose(stickman2, "fall", scale=1.5)
        self.play(
            stickman2.animate.shift(DOWN * 2).rotate(-0.3),
            run_time=1.5, rate_func=rate_functions.ease_in_quad
        )
        self.wait(0.5)

        # Shot 11: Pause + Regret (3s)
        stickman_set_pose(stickman2, "regret", scale=1.5)
        self.play(stickman2.animate.shift(UP * 2).rotate(0.3), run_time=1)
        self.wait(1)

        # Shot 12: Repentance Pose (4s) - fake orbit
        stickman_set_pose(stickman2, "dua", scale=1.5)
        self.play(
            Rotate(stickman2, angle=PI, about_point=ORIGIN),
            run_time=3, rate_func=rate_functions.ease_in_out_quad
        )
        self.wait(0.5)

        # Shot 13: Divine Light (5s)
        rays = create_god_rays(stickman2.get_top() + UP * 0.5, length=4, color=GOLD, opacity=0.4)
        particles = create_particles(stickman2.get_center() + UP * 1, count=30, radius=2, color=GOLD_LIGHT)

        self.play(FadeIn(rays), run_time=1)
        self.play(FadeIn(particles), run_time=1.5)
        self.wait(1)
        self.play(rays.animate.set_opacity(0.6), particles.animate.set_opacity(0.8), run_time=1.5)

        # Shot 14: Key/Door Symbol (3s)
        key = VGroup(
            Circle(radius=0.3, color=GOLD, stroke_width=3),
            Line(ORIGIN, RIGHT * 0.6, color=GOLD, stroke_width=3)
        ).move_to(stickman2.get_center() + RIGHT * 3 + UP * 2)

        door = VGroup(
            Rectangle(width=2, height=3.5, color=GOLD, stroke_width=3),
            Line(UP * 1.75, DOWN * 1.75, color=GOLD, stroke_width=3).shift(RIGHT * 1)
        ).move_to(stickman2.get_center() + RIGHT * 3 + UP * 0.5)

        self.play(FadeOut(rays), FadeOut(particles), run_time=0.5)
        self.play(FadeIn(key, scale=0.5), run_time=0.5)
        self.play(Rotate(key, angle=-PI/4), run_time=0.5)
        self.play(Transform(key, door), run_time=1)
        self.play(door[1].animate.shift(LEFT * 1.5), run_time=0.5)

        light_spill = Rectangle(width=3, height=4, color=GOLD_LIGHT, fill_opacity=0.3, stroke_width=0)
        light_spill.move_to(door.get_center() + RIGHT * 2)
        self.play(FadeIn(light_spill), run_time=0.5)

        # Shot 15: Verse Furqan:70 (6s)
        verse2 = quran_verse("﴿إِلَّا مَن تَابَ وَآمَنَ وَعَمِلَ عَمَلاً صَالِحاً فَأُولَٰئِكَ يُبَدِّلُ اللَّهُ سَيِّئَاتِهِمْ حَسَنَاتٍ وَكَانَ اللَّهُ غَفُوراً رَّحِيماً﴾",
                            font_size=34, color=TEXT, line_spacing=1.2)
        verse2_ref = arabic_text("[الفرقان: 70]", font_size=28, color=GOLD)
        verse2_ref.next_to(verse2, DOWN, buff=0.3)
        verse2_group = VGroup(verse2, verse2_ref).move_to(ORIGIN)

        # كلمات مفتاحية تتوهج
        key_words = VGroup()
        for word in ["تَابَ", "آمَنَ", "عَمِلَ"]:
            idx = verse2.text.find(word)
            if idx >= 0:
                # هذا تبسيط - في التطبيق الحقيقي نحتاج تقسيم النص
                pass

        self.play(FadeOut(section_title2), FadeOut(key), FadeOut(door), FadeOut(light_spill), FadeOut(stickman2), run_time=0.5)
        self.play(Write(verse2_group), run_time=4)
        self.wait(2)

        # Shot 16: 4 Conditions (8s)
        conditions = VGroup(
            arabic_text("1. الإقلاع عن الذنب فوراً", font_size=40, color=TEXT),
            arabic_text("2. الندم الصادق على ما مضى", font_size=40, color=TEXT),
            arabic_text("3. العزم الجازم ألا يعود إليه", font_size=40, color=TEXT),
            arabic_text("4. رد الحقوق إلى أهلها", font_size=40, color=TEXT),
        ).arrange(DOWN, buff=0.6, aligned_edge=RIGHT).move_to(ORIGIN)

        icons_cond = VGroup(
            Text("🚫", font_size=48),
            Text("💔", font_size=48),
            Text("🧠", font_size=48),
            Text("🤝", font_size=48),
        )

        for i, (cond, icon) in enumerate(zip(conditions, icons_cond)):
            icon.next_to(cond, RIGHT, buff=0.5)

        self.play(FadeOut(verse2_group), run_time=0.5)
        for i, (cond, icon) in enumerate(zip(conditions, icons_cond)):
            self.play(FadeIn(cond, shift=LEFT*0.5), FadeIn(icon, scale=0.5), run_time=0.8)
            self.wait(0.7)

        self.wait(1)
        self.play(FadeOut(conditions), FadeOut(icons_cond), run_time=0.5)

        # ========== SECTION 3: الحالة 3 - الحسنات (2:05 - 2:40) ==========
        section_title3 = arabic_text("الحالة 3: صاحب الحسنات الماحية", font_size=48, color=GREEN, weight=BOLD)
        section_title3.to_edge(UP, buff=0.5)
        self.play(Write(section_title3), run_time=1)

        stickman3 = create_stickman(1.5, TEXT)
        stickman3.move_to(ORIGIN)
        self.play(FadeIn(stickman3), run_time=0.5)

        # Shot 17: Prayer Cycle (5s) - 3 دورات
        for cycle in range(3):
            stickman_set_pose(stickman3, "pray_stand", scale=1.5)
            self.wait(0.3)
            stickman_set_pose(stickman3, "pray_bow", scale=1.5)
            self.wait(0.5)
            stickman_set_pose(stickman3, "pray_sujood", scale=1.5)
            self.wait(0.5)
            stickman_set_pose(stickman3, "pray_stand", scale=1.5)
            self.wait(0.3)

        # Shot 18: Charity Act (3s)
        stickman_set_pose(stickman3, "charity", scale=1.5)
        coin = Circle(radius=0.15, color=GOLD, fill_opacity=1, stroke_width=0)
        coin.move_to(stickman3[3].get_end() + RIGHT * 0.5)  # right arm end
        poor_hand = Line(LEFT * 0.5, ORIGIN, color=TEXT, stroke_width=3).move_to(RIGHT * 3)

        self.play(FadeIn(coin), run_time=0.2)
        self.play(coin.animate.move_to(poor_hand.get_start()), run_time=1, rate_func=rate_functions.ease_out_quad)
        self.play(FadeOut(coin), FadeIn(Text("😊", font_size=36).move_to(poor_hand.get_end() + UP * 0.5)), run_time=0.5)
        self.wait(0.5)

        # Shot 19: Dhikr (3s)
        stickman_set_pose(stickman3, "dhikr", scale=1.5)
        tasbeeh = VGroup(*[Circle(radius=0.08, color=GOLD, stroke_width=1).shift(RIGHT * i * 0.25) for i in range(10)])
        tasbeeh.move_to(stickman3[3].get_end() + RIGHT * 0.8)

        for i in range(33):
            self.play(tasbeeh[i % 10].animate.set_fill(GREEN, opacity=0.8).set_stroke(GREEN), run_time=0.05)
        self.wait(0.5)

        # Shot 20: Black Spots Fade (5s)
        spots = VGroup(*[Circle(radius=0.25, color="#1a1a1a", fill_opacity=1, stroke_width=0) for _ in range(5)])
        spots.arrange(RIGHT, buff=0.6).move_to(stickman3.get_center())

        for i, spot in enumerate(spots):
            glow = Circle(radius=0.4, color=GREEN, stroke_width=2, stroke_opacity=0)
            glow.move_to(spot)
            self.play(
                FadeIn(glow),
                spot.animate.set_fill(GREEN, opacity=0).set_stroke(GREEN, width=2),
                run_time=0.5, rate_func=rate_functions.ease_out_quad
            )
            self.play(FadeOut(glow), run_time=0.2)
            self.wait(0.1)

        # Shot 21: Counter Animation (3s) - UI
        counter_bg = RoundedRectangle(width=5, height=1.5, corner_radius=0.2, color=GRAY, fill_opacity=0.3)
        counter_bg.to_edge(UP, buff=1)
        bad_counter = arabic_text("سيئات: 5 → 0", font_size=36, color=RED_WARN)
        good_counter = arabic_text("حسنات: 0 → 5", font_size=36, color=GREEN)
        VGroup(bad_counter, good_counter).arrange(DOWN, buff=0.2).move_to(counter_bg)

        self.play(FadeIn(counter_bg), run_time=0.3)
        for i in range(6):
            self.play(
                Transform(bad_counter, arabic_text(f"سيئات: {5-i} → 0", font_size=36, color=RED_WARN).move_to(bad_counter)),
                Transform(good_counter, arabic_text(f"حسنات: {i} → 5", font_size=36, color=GREEN).move_to(good_counter)),
                run_time=0.4
            )

        # Shot 22: Verse Hud:114 (4s)
        verse3 = quran_verse("﴿وَأَقِمِ الصَّلَاةَ طَرَفَيِ النَّهَارِ وَزُلَفاً مِّنَ اللَّيْلِ ۚ إِنَّ الْحَسَنَاتِ يُذْهِبْنَ السَّيِّئَاتِ ۚ ذَٰلِكَ ذِكْرَى لِلذَّاكِرِينَ﴾",
                            font_size=34, color=TEXT, line_spacing=1.2)
        verse3_ref = arabic_text("[هود: 114]", font_size=28, color=GOLD)
        verse3_ref.next_to(verse3, DOWN, buff=0.3)
        verse3_group = VGroup(verse3, verse3_ref).move_to(ORIGIN)

        self.play(FadeOut(section_title3), FadeOut(stickman3), FadeOut(spots), FadeOut(counter_bg),
                  FadeOut(bad_counter), FadeOut(good_counter), FadeOut(tasbeeh), run_time=0.5)
        self.play(Write(verse3_group), run_time=3)
        self.wait(1)
        self.play(FadeOut(verse3_group), run_time=0.5)

        # ========== SECTION 4: الحالة 4 - الشرك (2:40 - 3:25) ==========
        section_title4 = arabic_text("الحالة 4: من مات على الشرك", font_size=48, color=RED_WARN, weight=BOLD)
        section_title4.to_edge(UP, buff=0.5)
        self.play(Write(section_title4), run_time=1)

        stickman4 = create_stickman(1.5, GRAY)
        stickman4.move_to(ORIGIN)
        stickman_set_pose(stickman4, "gray_idle", scale=1.5)
        self.play(FadeIn(stickman4), run_time=0.5)

        # Shot 23: Shirk Symbol (4s)
        shirk_symbol = VGroup(
            Polygon(UP * 0.8, LEFT * 0.6 + DOWN * 0.4, RIGHT * 0.6 + DOWN * 0.4, color=GRAY, stroke_width=4),
            Circle(radius=0.15, color=GRAY, stroke_width=3).shift(UP * 0.1)
        ).move_to(stickman4.get_center() + UP * 2.5)

        self.play(FadeIn(shirk_symbol, scale=0.5), run_time=1)
        self.play(shirk_symbol.animate.set_color(RED_WARN), run_time=1)
        self.wait(1)

        # Shot 24: Gray Atmosphere (3s) - desaturate
        self.play(
            stickman4.animate.set_color(GRAY),
            shirk_symbol.animate.set_color(GRAY),
            self.camera.background_color.animate.set_rgb([0.1, 0.1, 0.1]),
            run_time=2
        )
        self.wait(0.5)

        # Shot 25: Lock Closes (3s)
        lock = VGroup(
            Arc(radius=0.5, angle=PI, color=GRAY, stroke_width=4).shift(UP * 0.3),
            Rectangle(width=0.8, height=0.7, color=GRAY, stroke_width=4).shift(DOWN * 0.05),
            Line(ORIGIN, UP * 0.4, color=GRAY, stroke_width=4).shift(DOWN * 0.05)  # key
        ).move_to(stickman4.get_center() + RIGHT * 3)

        self.play(FadeIn(lock), run_time=0.5)
        self.play(Rotate(lock[2], angle=-0.3, about_point=lock[2].get_start()), run_time=0.5)
        self.play(lock[2].animate.shift(LEFT * 0.2).shift(DOWN * 0.1), run_time=0.3)
        self.play(lock.animate.set_color(RED_WARN), run_time=0.3)
        self.play(Flash(lock[2].get_end(), color=RED_WARN, line_length=0.3, num_lines=8), run_time=0.3)
        self.wait(0.5)

        # Shot 26: Verse Nisa:48 (5s)
        verse4 = quran_verse("﴿إِنَّ اللَّهَ لَا يَغْفِرُ أَن يُشْرَكَ بِهِ وَيَغْفِرُ مَا دُونَ ذَٰلِكَ لِمَن يَشَاءُ﴾",
                            font_size=38, color=TEXT)
        verse4_ref = arabic_text("[النساء: 48]", font_size=28, color=GOLD)
        verse4_ref.next_to(verse4, DOWN, buff=0.3)
        verse4_group = VGroup(verse4, verse4_ref).move_to(ORIGIN)

        # توهج "لا يغفر"
        self.play(FadeOut(section_title4), FadeOut(stickman4), FadeOut(shirk_symbol), FadeOut(lock), run_time=0.5)
        self.play(Write(verse4_group), run_time=4)
        self.wait(1)

        # Shot 27: Hope Verse Zumar:53 (7s) - Hard cut to light
        self.play(
            self.camera.background_color.animate.set_rgb([0.05, 0.05, 0.05]),
            run_time=0.3
        )

        hope_rays = create_god_rays(ORIGIN, num_rays=24, length=6, color=GOLD, opacity=0.5)
        hope_particles = create_particles(ORIGIN, count=50, radius=3, color=GOLD_LIGHT)

        verse5 = quran_verse("﴿قُلْ يَا عِبَادِيَ الَّذِينَ أَسْرَفُوا عَلَىٰ أَنفُسِهِمْ لَا تَقْنَطُوا مِن رَّحْمَةِ اللَّهِ ۚ إِنَّ اللَّهَ يَغْفِرُ الذُّنُوبَ جَمِيعاً ۚ إِنَّهُ هُوَ الْغَفُورُ الرَّحِيمُ﴾",
                            font_size=36, color=TEXT, line_spacing=1.3)
        verse5_ref = arabic_text("[الزمر: 53]", font_size=28, color=GOLD)
        verse5_ref.next_to(verse5, DOWN, buff=0.3)
        verse5_group = VGroup(verse5, verse5_ref).move_to(ORIGIN)

        stickman5 = create_stickman(1.5, GOLD_LIGHT)
        stickman5.move_to(DOWN * 2)
        stickman_set_pose(stickman5, "final_stand", scale=1.5)

        self.play(FadeOut(verse4_group), run_time=0.3)
        self.play(FadeIn(hope_rays), FadeIn(hope_particles), FadeIn(stickman5), run_time=1.5)
        self.play(Write(verse5_group), run_time=4)
        self.wait(1.5)

        # Shot 28: Commentary Shirk (4s)
        commentary4 = arabic_text("الشرك لا يُغفر لمَن مات عليه — لكن باب التوبة مفتوح ما دام النفس في الجسد.",
                                  font_size=36, color=TEXT_DIM, line_spacing=1.3)
        commentary4.move_to(DOWN * 3)

        self.play(FadeOut(verse5_group), run_time=0.5)
        self.play(Write(commentary4), run_time=2)
        self.wait(2)
        self.play(FadeOut(commentary4), FadeOut(stickman5), FadeOut(hope_rays), FadeOut(hope_particles), run_time=0.5)

        # ========== SECTION 5: الإطار العقائدي (3:25 - 3:50) ==========
        section_title5 = arabic_text("الإطار العقائدي الجامع", font_size=48, color=BLUE, weight=BOLD)
        section_title5.to_edge(UP, buff=0.5)
        self.play(Write(section_title5), run_time=1)

        # Shot 29: 4-Split Screen (6s)
        cases = VGroup()
        case_data = [
            ("المصرّ", RED_WARN, "أصر، لم يتب"),
            ("التائب", GOLD, "تاب، أقلع، ندم، عزم"),
            ("المحي", GREEN, "أتبع السيئة حسنة"),
            ("الشرك", GRAY, "مات عليه، لم يتب"),
        ]

        for i, (name, color, desc) in enumerate(case_data):
            box = Rectangle(width=7, height=5, color=color, stroke_width=3, fill_opacity=0.1)
            label = arabic_text(name, font_size=42, color=color, weight=BOLD)
            desc_text = arabic_text(desc, font_size=28, color=TEXT_DIM)
            VGroup(label, desc_text).arrange(DOWN, buff=0.3).move_to(box)
            cases.add(VGroup(box, label, desc_text))

        cases.arrange_in_grid(2, 2, buff=0.8).scale(0.8)

        for i, case in enumerate(cases):
            case.scale(0).move_to(ORIGIN)
            self.play(case.animate.scale(1.25).move_to(cases[i].get_center()), run_time=0.5, rate_func=rate_functions.ease_out_back)
            self.wait(0.1)

        self.wait(1)

        # Shot 30: Principles Build (8s)
        principles = VGroup(
            arabic_text("1. لا نحكم على مصير أحد بعينه", font_size=36, color=TEXT),
            arabic_text("2. الأصل في المسلم السلامة", font_size=36, color=TEXT),
            arabic_text("3. الرجاء والخوف جناحا المؤمن", font_size=36, color=TEXT),
            arabic_text("4. التقسيم \"حالات\" لا \"مراتب\" شرعية ثابتة", font_size=36, color=TEXT),
        ).arrange(DOWN, buff=0.7, aligned_edge=RIGHT).move_to(ORIGIN)

        lines = VGroup()
        for p in principles:
            line = Line(LEFT * 6, RIGHT * 6, color=BLUE, stroke_width=2).next_to(p, LEFT, buff=0.5)
            lines.add(line)

        self.play(FadeOut(section_title5), FadeOut(cases), run_time=0.5)
        for p, line in zip(principles, lines):
            self.play(
                Create(line, run_time=0.8),
                Write(p, run_time=0.8),
            )
            self.wait(0.5)

        # Shot 31: Key Verse Fatir:23 (4s)
        verse6 = quran_verse("﴿إِنَّمَا أَنتَ مُنذِرٌ﴾", font_size=56, color=GOLD)
        verse6_ref = arabic_text("[فاطر: 23]", font_size=28, color=GOLD)
        verse6_ref.next_to(verse6, DOWN, buff=0.3)
        verse6_group = VGroup(verse6, verse6_ref).move_to(ORIGIN)

        self.play(FadeOut(principles), FadeOut(lines), run_time=0.5)
        self.play(FadeIn(verse6_group, scale=1.1), run_time=1)
        self.play(verse6_group.animate.scale(1.02).scale(1/1.02), run_time=2, rate_func=rate_functions.there_and_back)
        self.wait(1)
        self.play(FadeOut(verse6_group), run_time=0.5)

        # ========== SECTION 6: الخاتمة (3:50 - 4:30) ==========
        # Shot 32: Single Stickman (4s)
        stickman_final = create_stickman(2, TEXT)
        stickman_final.move_to(ORIGIN)
        stickman_set_pose(stickman_final, "final_stand", scale=2)

        question = arabic_text("فأين أنت؟ وما حالك؟", font_size=56, color=GOLD, weight=BOLD)
        question.to_edge(UP, buff=1.5)

        self.play(FadeIn(stickman_final), Write(question), run_time=1.5)
        self.play(self.camera.frame.animate.scale(0.9).move_to(stickman_final), run_time=2.5, rate_func=rate_functions.ease_in_out_quad)
        self.wait(0.5)

        # Shot 33: Hand of Mercy (5s)
        hand = VGroup()
        palm = Ellipse(width=1.2, height=1.5, color=GOLD, stroke_width=4, fill_opacity=0.1)
        fingers = VGroup(*[Line(ORIGIN, UP * 1.2, color=GOLD, stroke_width=3).rotate(i * 0.3 - 0.6, about_point=ORIGIN).shift(UP * 0.75) for i in range(5)])
        hand.add(palm, fingers).move_to(UP * 3.5).scale(0)

        hand_glow = Circle(radius=2, color=GOLD, fill_opacity=0.1, stroke_width=0).move_to(hand.get_center())
        hand_particles = create_particles(hand.get_center() + DOWN * 1, count=20, radius=1.5, color=GOLD_LIGHT)

        self.play(hand.animate.scale(1), FadeIn(hand_glow), run_time=1.5, rate_func=rate_functions.ease_out_back)
        self.play(FadeIn(hand_particles), run_time=1)
        self.play(hand_glow.animate.scale(2).set_opacity(0.05), run_time=2, rate_func=rate_functions.ease_out_quad)

        # Shot 34: Door Opens Wide (6s)
        door_final = VGroup(
            Rectangle(width=8, height=12, color=GOLD, stroke_width=4),
            Line(UP * 6, DOWN * 6, color=GOLD, stroke_width=4).shift(RIGHT * 4)
        ).move_to(ORIGIN).scale(0)

        light_flood = Rectangle(width=1920/100, height=1080/100, color=GOLD_LIGHT, fill_opacity=0, stroke_width=0).move_to(ORIGIN)

        self.play(FadeOut(hand), FadeOut(hand_glow), FadeOut(hand_particles), FadeOut(question), run_time=0.5)
        self.play(door_final.animate.scale(1), run_time=2, rate_func=rate_functions.ease_out_quad)
        self.play(door_final[1].animate.shift(LEFT * 8), run_time=1.5)
        self.play(light_flood.animate.set_fill(opacity=0.8), run_time=2, rate_func=rate_functions.ease_out_quad)
        self.play(light_flood.animate.set_fill(opacity=0.3).scale(1.5), run_time=0.5)

        # Shot 35: Final Verse Tahrim:8 (4s)
        verse7 = quran_verse("﴿تُبْ إِلَى اللَّهِ تَوْبَةً نَّصُوحاً﴾", font_size=64, color=GOLD)
        verse7_ref = arabic_text("[التحريم: 8]", font_size=32, color=GOLD)
        verse7_ref.next_to(verse7, DOWN, buff=0.4)
        verse7_group = VGroup(verse7, verse7_ref).move_to(ORIGIN)

        self.play(FadeOut(door_final), FadeOut(light_flood), FadeOut(stickman_final), run_time=0.5)
        self.play(FadeIn(verse7_group, scale=1.1), run_time=1.5)
        self.wait(2.5)

        # Shot 36: End Screen (6s)
        end_title = arabic_text("هل كل المذنبين متساوون عند الله؟", font_size=56, color=GOLD, weight=BOLD)
        end_verse = quran_verse("﴿وَتُوبُوا إِلَى اللَّهِ جَمِيعاً أَيُّهَا الْمُؤْمِنُونَ لَعَلَّكُمْ تُفْلِحُونَ﴾", font_size=38, color=TEXT)
        end_verse_ref = arabic_text("[النور: 31]", font_size=28, color=GOLD)
        dua = arabic_text("اللهم تب علينا إنك أنت التواب الرحيم", font_size=42, color=GOLD_LIGHT)
        sources = arabic_text("مصادر: تفسير ابن كثير • السعدي • فتح الباري • فتاوى ابن باز/ابن عثيمين • islamqa.info",
                              font_size=24, color=TEXT_DIM)

        end_group = VGroup(end_title, end_verse, end_verse_ref, dua, sources).arrange(DOWN, buff=0.5).move_to(ORIGIN)

        self.play(FadeOut(verse7_group), run_time=0.5)
        self.play(FadeIn(end_group), run_time=1)
        self.wait(3)
        self.play(FadeOut(end_group), run_time=2)

        # Fade to black
        black = Rectangle(width=1920/100, height=1080/100, color=BLACK, fill_opacity=1, stroke_width=0)
        self.play(FadeIn(black), run_time=2)

# ===================== QUICK TEST SCENE (للاختبار السريع) =====================
class QuickTest(Scene):
    """مشهد اختبار سريع - يشغل في 30 ثانية"""
    def construct(self):
        stickman = create_stickman(2, WHITE)
        self.play(FadeIn(stickman))
        for pose in ["idle", "walk_1", "walk_2", "fall", "regret", "dua", "pray_stand", "pray_bow", "pray_sujood", "final_stand"]:
            stickman_set_pose(stickman, pose, scale=2)
            self.wait(0.3)
        self.play(FadeOut(stickman))

# ===================== RUN INSTRUCTIONS =====================
"""
لتشغيل الفيديو الكامل:
1. ثبت Python 3.10+ من python.org (وليس Microsoft Store)
2. ثبت Cairo: conda install -c conda-forge cairo  (أو من خلال GTK على ويندوز)
3. ثبت Manim: pip install manim
4. ثبت خط Amiri: حمل من fonts.google.com/specimen/Amiri
5. شغل: manim -pqh tawbah_video.py TawbahVideo

للاختبار السريع:
manim -pql tawbah_video.py QuickTest

خيارات الجودة:
- -pql : جودة منخفضة (480p15) - للاختبار السريع
- -pqm : جودة متوسطة (720p30)
- -pqh : جودة عالية (1080p60) - للإنتاج النهائي
- -pqk : جودة 4K (2160p60)

ملاحظات مهمة:
- النصوص العربية تحتاج خط يدعم التشكيل (Amiri, Scheherazade New, Noto Naskh Arabic)
- على ويندوز قد تحتاج تثبيت GTK3 لـ Cairo: https://github.com/tschoonj/GTK-for-Windows-Runtime-Environment-Installer
- إذا واجهت مشاكل مع Cairo، جرب: manim --renderer=cairo tawbah_video.py TawbahVideo
"""