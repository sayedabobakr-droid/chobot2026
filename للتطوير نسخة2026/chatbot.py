import tkinter as tk
import pyttsx3
import webbrowser
import time
import threading
import os
import pygame

# ------------------ إعداد الصوت للنطق ------------------
wel = pyttsx3.init()
voices = wel.getProperty("voices")
wel.setProperty("voice", voices[0].id)

def Speak(text):
    """تستخدم pyttsx3 للنطق، وهي عملية حظر (blocking) لذلك هي مناسبة للتشغيل في خيط ثانوي."""
    wel.say(text)
    wel.runAndWait()

# ------------------ تشغيل الصوتيات ------------------
def play_audio(path):
    """تشغيل ملف صوتي باستخدام pygame، وهي عملية حظر (blocking)."""
    if os.path.exists(path):
        try:
            # تهيئة pygame.mixer في كل مرة للتأكد من أنها جاهزة للتشغيل
            # إذا كانت هذه الدالة تعمل في خيوط متوازية، قد تحتاج إلى إدارة التهيئة بحذر أكبر
            # لكن لهذا النمط من الاستخدام، هذا يكفي.
            if not pygame.mixer.get_init():
                pygame.mixer.init()
            
            pygame.mixer.music.load(path)
            pygame.mixer.music.play()
            while pygame.mixer.music.get_busy():
                time.sleep(0.1)
        except Exception as e:
            # يجب التعامل مع خطأ عدم العثور على ملفات الصوت أو عدم تهيئة pygame
            print(f"خطأ في تشغيل الصوت: {e}")
    else:
        print(f"ملف الصوت غير موجود: {path}")

# ------------------ صوت قبل فتح موقع ------------------
def play_site_audio_then_open(site_url, audio_file):
    """تشغيل الصوت ثم فتح الموقع. يتم تشغيلها في خيط ثانوي."""
    play_audio(audio_file)
    webbrowser.open(site_url)

# ------------------ صوت ثم إغلاق البرنامج (التعديل المطلوب) ------------------
def play_goodbye_and_close(audio_file):
    """تشغيل صوت الوداع ثم إغلاق واجهة المستخدم (GUI)."""
    # 1. تشغيل الصوت
    play_audio(audio_file)
    
    # 2. تحديث الحالة إلى "جار إغلاق البرنامج..." (آمن للخيوط)
    set_status_text("جار إغلاق البرنامج...")
    
    # 3. إغلاق واجهة المستخدم الرسومية بأمان على الخيط الرئيسي.
    try:
        # root.after(0, ...) يضمن أن الأمر root.quit() يتم تنفيذه على الخيط الرئيسي لـ Tkinter
        root.after(0, root.quit)
    except Exception as e:
        print(f"خطأ في إغلاق الواجهة: {e}")


# ------------------ تعريف الأوامر ------------------
commands = {
    
    # الترحيب
    "صباح الفل": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "good_morning1.mp3")),
    "صباح الخير": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "good_morning1.mp3")),
    "صباح الورود": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "good_morning1.mp3")),
    "صباح الورد": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "good_morning1.mp3")),
    "صباح الفول": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "good_morning1.mp3")),
    "اهلا": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "hello2.mp3")),
    "هاي": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "hello2.mp3")),
    "مرحبا": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "hello2.mp3")),

    #التمسية
    "مساء الفل": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "goodevening.mp3")),
    "مساء الخير": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "goodevening.mp3")),
    "مساء الفول": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "goodevening.mp3")),
    "مساء الورود": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "goodevening.mp3")),
    "مساء الورد": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "goodevening.mp3")),
    
    # 👋 الوداع (تم التعديل لاستخدام دالة الإغلاق الجديدة)
    "الى اللقاء": lambda: play_goodbye_and_close(os.path.join(os.getcwd(), "sounds", "goodbye.mp3")),
    "الى القاء": lambda: play_goodbye_and_close(os.path.join(os.getcwd(), "sounds", "goodbye.mp3")),
    "إلى القاء": lambda: play_goodbye_and_close(os.path.join(os.getcwd(), "sounds", "goodbye.mp3")),
    "إلى ألقاء": lambda: play_goodbye_and_close(os.path.join(os.getcwd(), "sounds", "goodbye.mp3")),
    "مع السلامة": lambda: play_goodbye_and_close(os.path.join(os.getcwd(), "sounds", "goodbye.mp3")),
    "وداع": lambda: play_goodbye_and_close(os.path.join(os.getcwd(), "sounds", "goodbye.mp3")),
    "إلى اللقاء": lambda: play_goodbye_and_close(os.path.join(os.getcwd(), "sounds", "goodbye.mp3")),
    "إلى أللقاء": lambda: play_goodbye_and_close(os.path.join(os.getcwd(), "sounds", "goodbye.mp3")),


    #التصفح
    "التصفح قليلا": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "chose_y_f_t.mp3")),
    "ان اتصفح": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "chose_y_f_t.mp3")),
    
    #الحكمه
    "الحكمه": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "hekm.mp3")),
    "حكيم": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "hekm.mp3")),
    "الحكمه بالتفصيل": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "hekm.mp3")),
    "حكيم بالتفصيل": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "hekm.mp3")),
    "الحكمه تفصيلا": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "hekm.mp3")),
    "حكيم تفصيلا": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "hekm.mp3")),
    "الحكمه تفصيليا": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "hekm.mp3")),
    "حكيم تفصيليا": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "hekm.mp3")),
    
    #اليوتيوب (شرح)
    "اليوتيوب تفصيليا": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "youtup1.mp3")),
    "اليوتيوب بالتفصيل": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "youtup1.mp3")),
    "استخدام اليوتيوب": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "youtup1.mp3")),
    "هو اليوتيوب": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "youtup1.mp3")),
    "يوتيوب تفصيليا": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "youtup1.mp3")),
    "يوتيوب بالتفصيل": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "youtup1.mp3")),
    "استخدام يوتيوب": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "youtup1.mp3")),
    "هو يوتيوب": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "youtup1.mp3")),
    "اليو تيوب تفصيليا": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "youtup1.mp3")),
    "اليو تيوب بالتفصيل": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "youtup1.mp3")),
    "استخدام اليو تيوب": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "youtup1.mp3")),
    "هو يو تيوب": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "youtup1.mp3")),
    "يو تيوب تفصيليا": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "youtup1.mp3")),
    "يو تيوب بالتفصيل": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "youtup1.mp3")),
    "استخدام يو تيوب": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "youtup1.mp3")),
    "هو يو تيوب": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "youtup1.mp3")),
    "اليوت يوب تفصيليا": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "youtup1.mp3")),
    "اليوت يوب بالتفصيل": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "youtup1.mp3")),
    "استخدام اليوت يوب": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "youtup1.mp3")),
    "هو يوت يوب": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "youtup1.mp3")),
    "يوت يوب تفصيليا": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "youtup1.mp3")),
    "يوت يوب بالتفصيل": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "youtup1.mp3")),
    "استخدام يوت يوب": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "youtup1.mp3")),
    "هو يوت يوب": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "youtup1.mp3")),

    # فيس بوك (شرح)
    "الفيس بوك تفصيليا": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "facbook1.mp3")),
    "الفيس بوك بالتفصيل": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "facbook1.mp3")),
    "استخدام الفيس بوك": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "facbook1.mp3")),
    "هو الفيس بوك": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "facbook1.mp3")),
    "فيس بوك تفصيليا": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "facbook1.mp3")),
    "فيس بوك بالتفصيل": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "facbook1.mp3")),
    "استخدام فيس بوك": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "facbook1.mp3")),
    "هو فيس بوك": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "facbook1.mp3")),
    "الفيسبوك تفصيليا": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "facbook1.mp3")),
    "الفيسبوك بالتفصيل": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "facbook1.mp3")),
    "استخدام الفيسبوك": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "facbook1.mp3")),
    "هو الفيسبوك": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "facbook1.mp3")),
    "فيسبوك تفصيليا": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "facbook1.mp3")),
    "فيسبوك بالتفصيل": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "facbook1.mp3")),
    "استخدام فيسبوك": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "facbook1.mp3")),
    "هو فيسبوك": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "facbook1.mp3")),
    
    # تيك توك (شرح)
    "التيك توك تفصيليا": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "taketook1.mp3")),
    "التيك توك بالتفصيل": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "taketook1.mp3")),
    "استخدام التيك توك": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "taketook1.mp3")),
    "هو التيك توك": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "taketook1.mp3")),
    "تيك توك تفصيليا": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "taketook1.mp3")),
    "تيك توك بالتفصيل": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "taketook1.mp3")),
    "استخدام تيك توك": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "taketook1.mp3")),
    "هو تيك توك": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "taketook1.mp3")),
    "التيكتوك تفصيليا": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "taketook1.mp3")),
    "التيكتوك بالتفصيل": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "taketook1.mp3")),
    "استخدام التيكتوك": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "taketook1.mp3")),
    "هو التيكتوك": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "taketook1.mp3")),
    "تيكتوك تفصيليا": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "taketook1.mp3")),
    "تيكتوك بالتفصيل": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "taketook1.mp3")),
    "استخدام تيكتوك": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "taketook1.mp3")),
    "هو تيكتوك": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "taketook1.mp3")),
    
    # واتساب (شرح)
    "الواتساب تفصيليا": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "what'sapp1.mp3")),
    "الواتساب بالتفصيل": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "what'sapp1.mp3")),
    "الواتساب التيك توك": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "what'sapp1.mp3")),
    "هو الواتساب": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "what'sapp1.mp3")),
    "واتساب تفصيليا": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "what'sapp1.mp3")),
    "واتساب بالتفصيل": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "what'sapp1.mp3")),
    "استخدام وتساب": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "what'sapp1.mp3")),
    "هو وتساب": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "what'sapp1.mp3")),
    "الواتس اب تفصيليا": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "what'sapp1.mp3")),
    "الواتس اب بالتفصيل": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "what'sapp1.mp3")),
    "استخدام الوتس اب": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "what'sapp1.mp3")),
    "هو الوتس اب": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "what'sapp1.mp3")),
    "واتس اب تفصيليا": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "what'sapp1.mp3")),
    "واتس اب بالتفصيل": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "what'sapp1.mp3")),
    "استخدام واتس اب": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "what'sapp1.mp3")),
    "هو واتس اب": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "what'sapp1.mp3")),
    
    # هل انت بشري
    "بشريا": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "nohumn.mp3")),
    "انسان": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "nohumn.mp3")),
    "انسانا": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "nohumn.mp3")),
    "بشري": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "nohumn.mp3")),


    # شرح جيميناي
    "جيميناي تفصيليا": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "gimnay1.mp3")),
    "جيميناي بالتفصيل": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "gimnay1.mp3")),
    "استخدام جيميناي": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "gimnay1.mp3")),
    "هو جيميناي": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "gimnay1.mp3")),
    "جمناي تفصيليا": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "gimnay1.mp3")),
    "جمناي بالتفصيل": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "gimnay1.mp3")),
    "استخدام جمناي": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "gimnay1.mp3")),
    "هو جمناي": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "gimnay1.mp3")),
    "جيمناي تفصيليا": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "gimnay1.mp3")),
    "جيمناي بالتفصيل": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "gimnay1.mp3")),
    "استخدام جيمناي": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "gimnay1.mp3")),
    "هو جيمناي": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "gimnay1.mp3")),
    "جميناي تفصيليا": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "gimnay1.mp3")),
    "جميناي بالتفصيل": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "gimnay1.mp3")),
    "استخدام جميناي": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "gimnay1.mp3")),
    "هو جميناي": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "gimnay1.mp3")),


    # شرح شات جي بي تي
    "جي بي تي تفصيليا": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "shatgpt1.mp3")),
    "جي بي تي بالتفصيل": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "shatgpt1.mp3")),
    "استخدام جي بي تي": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "shatgpt1.mp3")),
    "هو جي بي تي": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "shatgpt1.mp3")),
    "جيبيتي تفصيليا": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "shatgpt1.mp3")),
    "جيبي تي بالتفصيل": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "shatgpt1.mp3")),
    "استخدام جيبي تي": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "shatgpt1.mp3")),
    "هو جيبي تي": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "shatgpt1.mp3")),
    "جيبيتي تفصيليا": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "shatgpt1.mp3")),
    "جيبيتي بالتفصيل": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "shatgpt1.mp3")),
    "استخدام جيبيتي": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "shatgpt1.mp3")),
    "هو جيبيتي": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "shatgpt1.mp3")),
    "شات جي بي تي تفصيليا": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "shatgpt1.mp3")),
    "شات جي بي تي بالتفصيل": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "shatgpt1.mp3")),
    "استخدام شات جي بي تي": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "shatgpt1.mp3")),
    "هو شات جي بي تي": lambda: play_audio(os.path.join(os.getcwd(), "sounds", "shatgpt1.mp3")),
    
    # ------------------ أوامر فتح المواقع ------------------
    "يوتيوب": lambda: play_site_audio_then_open(
        "https://www.youtube.com",
        os.path.join(os.getcwd(), "sounds", "youtup.mp3") 
    ),
    "جوجل": lambda: play_site_audio_then_open(
        "https://www.google.com/",
        os.path.join(os.getcwd(), "sounds", "gogle.mp3")
    ),
    "لابس": lambda: play_site_audio_then_open(
        "https://elevenlabs.io/app/speech-synthesis/text-to-speech",
        os.path.join(os.getcwd(), "sounds", "ElevenLabs.mp3")
    ),
    "صنع صوت بالذكاء الاصتناعي": lambda: play_site_audio_then_open(
        "https://elevenlabs.io/app/speech-synthesis/text-to-speech",
        os.path.join(os.getcwd(), "sounds", "ElevenLabs.mp3")
    ),
        
    "بي": lambda: play_site_audio_then_open(
        "https://chatgpt.com/",
        os.path.join(os.getcwd(), "sounds", "shatgpt.mp3")
    ),
    "افتح فاسبوك": lambda: play_site_audio_then_open(
        "https://www.facebook.com/checkpoint/828281030927956/?next=https%3A%2F%2Fwww.facebook.com%2F#",
        os.path.join(os.getcwd(), "sounds", "facbook.mp3")
    ),
    "افتح فيسبوك": lambda: play_site_audio_then_open(
        "https://www.facebook.com/checkpoint/828281030927956/?next=https%3A%2F%2Fwww.facebook.com%2F#",
        os.path.join(os.getcwd(), "sounds", "facbook.mp3")
    ),
    "افتح فيس بوك": lambda: play_site_audio_then_open(
        "https://www.facebook.com/checkpoint/828281030927956/?next=https%3A%2F%2Fwww.facebook.com%2F#",
        os.path.join(os.getcwd(), "sounds", "facbook.mp3")
    ),
    "افتح فاس بوك": lambda: play_site_audio_then_open(
        "https://www.facebook.com/checkpoint/828281030927956/?next=https%3A%2F%2Fwww.facebook.com%2F#",
        os.path.join(os.getcwd(), "sounds", "facbook.mp3")
    ),
        
    "جيميناي": lambda: play_site_audio_then_open(
        "https://gemini.google.com/app?is_sa=1&is_sa=1&android-min-version=301356232&ios-min-version=322.0&campaign_id=bkws&utm_source=sem&utm_source=google&utm_medium=paid-media&utm_medium=cpc&utm_campaign=bkws&utm_campaign=2024arEG_gemfeb&pt=9008&mt=8&ct=p-growth-sem-bkws&gclsrc=aw.ds&gad_source=1&gad_campaignid=20437330728&gbraid=0AAAAApk5BhknKYNdB3TSywvYU69fzIVxG&gclid=Cj0KCQiAosrJBhD0ARIsAHebCNpM-OufEpcl6JLHHs4xbJzMakyoeSkP2qL5pm6azyn-xf1bD6jHkfYaAvF3EALw_wcB",
        os.path.join(os.getcwd(), "sounds", "gimnay.mp3")
    ),

    "جمناي": lambda: play_site_audio_then_open(
        "https://gemini.google.com/app?is_sa=1&is_sa=1&android-min-version=301356232&ios-min-version=322.0&campaign_id=bkws&utm_source=sem&utm_source=google&utm_medium=paid-media&utm_medium=cpc&utm_campaign=bkws&utm_campaign=2024arEG_gemfeb&pt=9008&mt=8&ct=p-growth-sem-bkws&gclsrc=aw.ds&gad_source=1&gad_campaignid=20437330728&gbraid=0AAAAApk5BhknKYNdB3TSywvYU69fzIVxG&gclid=Cj0KCQiAosrJBhD0ARIsAHebCNpM-OufEpcl6JLHHs4xbJzMakyoeSkP2qL5pm6azyn-xf1bD6jHkfYaAvF3EALw_wcB",
        os.path.join(os.getcwd(), "sounds", "gimnay.mp3")
    ),

    "جيمناي": lambda: play_site_audio_then_open(
        "https://gemini.google.com/app?is_sa=1&is_sa=1&android-min-version=301356232&ios-min-version=322.0&campaign_id=bkws&utm_source=sem&utm_source=google&utm_medium=paid-media&utm_medium=cpc&utm_campaign=bkws&utm_campaign=2024arEG_gemfeb&pt=9008&mt=8&ct=p-growth-sem-bkws&gclsrc=aw.ds&gad_source=1&gad_campaignid=20437330728&gbraid=0AAAAApk5BhknKYNdB3TSywvYU69fzIVxG&gclid=Cj0KCQiAosrJBhD0ARIsAHebCNpM-OufEpcl6JLHHs4xbJzMakyoeSkP2qL5pm6azyn-xf1bD6jHkfYaAvF3EALw_wcB",
        os.path.join(os.getcwd(), "sounds", "gimnay.mp3")
    ),

    "جميناي": lambda: play_site_audio_then_open(
        "https://gemini.google.com/app?is_sa=1&is_sa=1&android-min-version=301356232&ios-min-version=322.0&campaign_id=bkws&utm_source=sem&utm_source=google&utm_medium=paid-media&utm_medium=cpc&utm_campaign=bkws&utm_campaign=2024arEG_gemfeb&pt=9008&mt=8&ct=p-growth-sem-bkws&gclsrc=aw.ds&gad_source=1&gad_campaignid=20437330728&gbraid=0AAAAApk5BhknKYNdB3TSywvYU69fzIVxG&gclid=Cj0KCQiAosrJBhD0ARIsAHebCNpM-OufEpcl6JLHHs4xbJzMakyoeSkP2qL5pm6azyn-xf1bD6jHkfYaAvF3EALw_wcB",
        os.path.join(os.getcwd(), "sounds", "gimnay.mp3")
    ),
}


# ------------------ واجهة المستخدم ------------------
root = tk.Tk()
root.title("برنامج الأوامر الصوتية")
root.geometry("500x250")

entry = tk.Entry(root, font=("Arial", 16))
entry.pack(pady=30, padx=20, fill=tk.X)
entry.focus()

status_label = tk.Label(root, text="", font=("Arial", 14))
status_label.pack(pady=10)


# ------------------ دالة مساعدة لتحديث حالة الواجهة (الحل) ------------------
def set_status_text(text):
    """
    يقوم بتحديث نص ملصق الحالة status_label بأمان على الخيط الرئيسي (Main Thread).
    """
    try:
        root.after(0, lambda: status_label.config(text=text))
    except Exception as e:
        print(f"فشل تحديث حالة الواجهة: {e}")

def clear_entry_text():
    """مسح حقل الإدخال بأمان على الخيط الرئيسي."""
    try:
        root.after(0, lambda: entry.delete(0, tk.END))
    except Exception as e:
        print(f"فشل مسح حقل الإدخال: {e}")

# ------------------ تنفيذ الأمر (مُعدَّل ليصبح آمنًا للخيوط) ------------------
def execute_command():
    """
    ينفذ الأمر في خيط ثانوي. جميع تحديثات الواجهة تتم باستخدام set_status_text.
    """
    text = entry.get().lower()
    clear_entry_text() 
    
    found = False
    for keyword in commands:
        if keyword in text:
            found = True
            
            # 1. تحديث الحالة بـ "انتظر..." (آمن)
            set_status_text("انتظر...")
            Speak("انتظر")
            time.sleep(2)

            # 2. تحديث الحالة بـ "جار تنفيذ الأمر: {keyword}" (آمن)
            set_status_text(f"جار تنفيذ الأمر: {keyword}")
            Speak(f"جار تنفيذ الأمر: {keyword}")
            
            # تنفيذ الأمر الفعلي
            commands[keyword]()
            
            # 3. تحديث الحالة بـ "تم التنفيذ" إذا لم يكن الأمر هو "وداع"
            # تم استبعاد تحديث "تم التنفيذ" إذا كان الأمر هو الإغلاق، لأن دالة الإغلاق ستغلق النافذة.
            if not any(word in keyword for word in ["لقاء", "سلامة", "وداع"]):
                set_status_text("تم التنفيذ")
            
            break

    if not found:
        Speak("الكلمة غير معروفة")
        # 4. تحديث الحالة بـ "الكلمة غير معروفة" (آمن)
        set_status_text("الكلمة غير معروفة")

# ------------------ تشغيل الأصوات الترحيبية عند بدء البرنامج ------------------
# مسار ملف hello1.mp3
hello_sound = os.path.join(os.getcwd(), "sounds", "hello1.mp3")

# ضع ملفاتك الصوتية داخل مجلد "sounds" في نفس مكان البرنامج
welcome_sounds = [
    os.path.join(os.getcwd(), "sounds", "welcom1.mp3"),
    os.path.join(os.getcwd(), "sounds", "welcom2.mp3")
]

# تشغيل الأصوات في خيط مستقل حتى لا يتوقف واجهة البرنامج
def play_welcome_sounds():
    play_audio(hello_sound)
    for sound in welcome_sounds:
        play_audio(sound)

# بدء تشغيل الأصوات الترحيبية عند بداية البرنامج
threading.Thread(target=play_welcome_sounds).start()


# ربط الأزرار والأحداث لبدء execute_command في خيط ثانوي
execute_btn = tk.Button(root, text="إرسال", bg="green", fg="white", font=("Arial", 14),
                        # الأمر يبدأ خيطًا جديدًا لـ execute_command
                        command=lambda: threading.Thread(target=execute_command).start())
execute_btn.pack(pady=10)

root.bind('<Return>', lambda event: threading.Thread(target=execute_command).start())

root.mainloop()