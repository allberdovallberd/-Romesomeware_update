from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.db import models
from django.utils import timezone
from datetime import datetime
import time

from .models import DemoLog, RansomwareStats


# =========================
# PUBLIC SAHYPALAR
# =========================

def home(request):
    return render(request, 'home.html')


def about(request):
    return render(request, 'about.html')


def history(request):
    timeline = [
        {"year": "1989", "event": "Ilkinji ransomware — AIDS Trojan", "details": "Floppy disk arkaly ýaýrady"},
        {"year": "2005", "event": "Archiveus — RSA-1024", "details": "Faýllary şifrledi"},
        {"year": "2013", "event": "CryptoLocker", "details": "Bitcoin bilen pul talap etdi"},
        {"year": "2017", "event": "WannaCry", "details": "200,000+ kompýuter"},
        {"year": "2020", "event": "Ryuk", "details": "Beýik kompaniýalar"},
        {"year": "2022", "event": "LockBit 3.0", "details": "RaaS modeli"},
        {"year": "2024", "event": "AI Phishing", "details": "Chatbotlar bilen phishing"},
    ]
    return render(request, 'history.html', {'timeline': timeline})


def how_it_works(request):
    steps = [
        {"step": 1, "title": "Infektsiýa", "desc": "Phishing ýa-da zyýanly faýl"},
        {"step": 2, "title": "Ýaýramak", "desc": "Sistema boýunça ýaýraýar"},
        {"step": 3, "title": "Şifrlemek", "desc": "AES / RSA"},
        {"step": 4, "title": "Talap", "desc": "Crypto bilen pul talap edýär"},
        {"step": 5, "title": "Açmak", "desc": "Köplenç açmaýar"},
    ]
    return render(request, 'how_it_works.html', {'steps': steps})


def protection(request):
    protections = [
        {"method": "Backup", "desc": "3-2-1 düzgün"},
        {"method": "Antivirus", "desc": "Täzelenýän AV"},
        {"method": "Update", "desc": "OS & Programma täzeläň"},
        {"method": "Email", "desc": "Şübheli email açmaň"},
        {"method": "Password", "desc": "Güýçli parol"},
        {"method": "2FA", "desc": "Iki tapgyrly gorag"},
        {"method": "RDP", "desc": "Gerek bolmasa ýapyň"},
        {"method": "Training", "desc": "Okuwlar"},
    ]
    return render(request, 'protection.html', {'protections': protections})


# =========================
# DEMO BÖLÜMI
# =========================

def demo_start(request):
    request.session.flush()
    request.session['demo_step'] = 1
    return render(request, 'demo_start.html')


def login_phish(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        log = DemoLog.objects.create(
            username=username,
            password=password,
            ip_address=request.META.get('REMOTE_ADDR'),
            user_agent=request.META.get('HTTP_USER_AGENT', ''),
            timestamp=datetime.now()
        )

        request.session['log_id'] = log.id
        request.session['demo_step'] = 2
        return redirect('sms_notification')

    return render(request, 'login_phish.html')


def sms_notification(request):
    return render(request, 'sms_notification.html')


def gmail_phish(request):
    if request.method == 'POST':
        gmail = request.POST.get('gmail')
        gmail_pass = request.POST.get('gmail_pass')

        log_id = request.session.get('log_id')
        if log_id:
            log = DemoLog.objects.get(id=log_id)
            log.gmail = gmail
            log.gmail_password = gmail_pass
            log.save()

        request.session['demo_step'] = 3
        return redirect('second_sms')

    return render(request, 'gmail_phish.html')


def second_sms(request):
    return render(request, 'second_sms.html')


def ransom_demand(request):
    if request.method == 'POST':
        request.session['paid_ransom'] = True

        log_id = request.session.get('log_id')
        if log_id:
            log = DemoLog.objects.get(id=log_id)
            log.payment_made = True
            log.payment_amount = 50
            log.save()

        return redirect('payment_processing')

    return render(request, 'ransom_demand.html')


def payment_processing(request):
    time.sleep(2)
    return render(request, 'payment_processing.html')


def payment_result(request):
    return render(request, 'payment_result.html')


def lesson_learned(request):
    return render(request, 'lesson_learned.html')


def reset_demo(request):
    request.session.flush()
    return redirect('demo_start')


# =========================
# ADMIN PANEL (LOGIN YOK ❌)
# =========================

def admin_dashboard(request):
    stats, _ = RansomwareStats.objects.get_or_create(id=1)

    recent_logs = DemoLog.objects.order_by('-timestamp')[:10]

    payment_stats = {
        'total_users': DemoLog.objects.count(),
        'total_payments': DemoLog.objects.filter(payment_made=True).count(),
        'total_amount': DemoLog.objects.aggregate(
            total=models.Sum('payment_amount')
        )['total'] or 0,
    }

    context = {
        'stats': stats,
        'recent_logs': recent_logs,
        'payment_stats': payment_stats,
    }
    return render(request, 'admin/dashboard.html', context)


def admin_logs(request):
    logs = DemoLog.objects.order_by('-timestamp')

    search = request.GET.get('search')
    if search:
        logs = logs.filter(
            models.Q(username__icontains=search) |
            models.Q(gmail__icontains=search) |
            models.Q(ip_address__icontains=search)
        )

    return render(request, 'admin/logs.html', {'logs': logs})


def admin_payments(request):
    payments = DemoLog.objects.filter(payment_made=True)

    total_amount = payments.aggregate(
        total=models.Sum('payment_amount')
    )['total'] or 0

    return render(
        request,
        'admin/payments.html',
        {'payments': payments, 'total_amount': total_amount}
    )


from django.shortcuts import render, redirect
from django.db.models import Sum, Count, Q
from django.db import transaction
from .models import DemoLog, RansomwareStats

def admin_settings(request):
    try:
        # 1. Häzirki statistikany hasaplaýarys
        total_demo_users = DemoLog.objects.count()
        total_payments = DemoLog.objects.filter(payment_made=True).count()
        
        # Decimal toplamak üçin filter ulanýarys
        payment_amount_result = DemoLog.objects.filter(
            payment_made=True
        ).aggregate(
            total=Sum('payment_amount')
        )
        total_amount = payment_amount_result['total'] or 0
        
        # 2. Statistikany täzeleýäris ýa-da döredýäris
        stats, created = RansomwareStats.objects.get_or_create(
            id=1,
            defaults={
                'total_demo_users': total_demo_users,
                'total_payments': total_payments,
                'total_amount': total_amount,
            }
        )
        
        # 3. Eger model bar bolsa, täzeleýäris
        if not created:
            stats.total_demo_users = total_demo_users
            stats.total_payments = total_payments
            stats.total_amount = total_amount
            stats.save()
        
        # 4. Reset statistika button-a basanda
        if request.method == 'POST' and 'reset_stats' in request.POST:
            # Atom iş (transaction) içinde amala aşyrmak gowy
            with transaction.atomic():
                # DemoLog-lary arassalaýarys
                DemoLog.objects.all().delete()
                
                # Statistikany nola çykarýarys
                stats.total_demo_users = 0
                stats.total_payments = 0
                stats.total_amount = 0
                stats.save()
            
            # Dashboard-a gaýtýarys
            return redirect('admin_dashboard')
        
        context = {
            'stats': stats,
        }
        return render(request, 'admin/settings.html', context)
        
    except Exception as e:
        # Hata ýüze çykanda
        print(f"Error in admin_settings: {e}")
        # Boş stats döredýäris
        empty_stats = {
            'total_demo_users': 0,
            'total_payments': 0,
            'total_amount': 0,
            'last_updated': timezone.now(),
        }
        return render(request, 'admin/settings.html', {'stats': empty_stats})


def admin_logout(request):
    request.session.flush()
    return redirect('/')
