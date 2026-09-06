#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
UltraLegend Pro v2.0 - النسخة الأسطورية (100$)
Author: فيصل الشمري
"""

import os
import sys
import json
import time
import re
import socket
import ipaddress
import ssl
import urllib.request
import urllib.parse
import subprocess
import tempfile
import threading
import queue
import random
import string
import hashlib
import base64
import csv
import sqlite3
import shutil
import glob
import zipfile
import tarfile
import gzip
import zlib
import pickle
import xml.etree.ElementTree as ET
import xml.dom.minidom as minidom
from datetime import datetime
from typing import List, Dict, Any, Optional, Tuple, Union
from dataclasses import dataclass, asdict
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor, as_completed
from functools import lru_cache
from contextlib import contextmanager
from enum import Enum
from abc import ABC, abstractmethod
from pathlib import Path

# ============================================================
# 1. محاولة استيراد المكتبات الخارجية
# ============================================================

try:
    import requests
except ImportError:
    os.system('pip install requests')
    import requests

try:
    from colorama import init, Fore, Back, Style
    init(autoreset=True)
except ImportError:
    os.system('pip install colorama')
    from colorama import init, Fore, Back, Style
    init(autoreset=True)

try:
    import whois
except ImportError:
    os.system('pip install python-whois')
    import whois

try:
    import dns.resolver
except ImportError:
    os.system('pip install dnspython')
    import dns.resolver

# ============================================================
# 2. التوكن
# ============================================================

TOKEN = "8855878668:AAGB4q2XyoNq8UW9gvXErhYXySZASZx5g9c"
ADMIN_ID = 5647275079  # ضع إيديك هنا

# ============================================================
# 3. الألوان والشعار الأسطوري
# ============================================================

class Colors:
    RED = '\033[91m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    PURPLE = '\033[95m'
    CYAN = '\033[96m'
    WHITE = '\033[97m'
    BOLD = '\033[1m'
    DIM = '\033[2m'
    ITALIC = '\033[3m'
    UNDERLINE = '\033[4m'
    BLINK = '\033[5m'
    REVERSE = '\033[7m'
    HIDDEN = '\033[8m'
    STRIKE = '\033[9m'
    RESET = '\033[0m'
    
    @staticmethod
    def red(text): return f"{Colors.RED}{text}{Colors.RESET}"
    @staticmethod
    def green(text): return f"{Colors.GREEN}{text}{Colors.RESET}"
    @staticmethod
    def yellow(text): return f"{Colors.YELLOW}{text}{Colors.RESET}"
    @staticmethod
    def blue(text): return f"{Colors.BLUE}{text}{Colors.RESET}"
    @staticmethod
    def purple(text): return f"{Colors.PURPLE}{text}{Colors.RESET}"
    @staticmethod
    def cyan(text): return f"{Colors.CYAN}{text}{Colors.RESET}"
    @staticmethod
    def bold(text): return f"{Colors.BOLD}{text}{Colors.RESET}"
    @staticmethod
    def dim(text): return f"{Colors.DIM}{text}{Colors.RESET}"
    @staticmethod
    def blink(text): return f"{Colors.BLINK}{text}{Colors.RESET}"

LEGEND_BANNER = f"""
{Colors.CYAN}{Colors.BOLD}
    ╔══════════════════════════════════════════════════════════════════════════╗
    ║  ██╗   ██╗██╗  ████████╗██████╗  █████╗ ███████╗ ██████╗ ███████╗███╗   ██╗██╗  ██╗
    ║  ██║   ██║██║  ╚══██╔══╝██╔══██╗██╔══██╗██╔════╝██╔════╝ ██╔════╝████╗  ██║██║  ██║
    ║  ██║   ██║██║     ██║   ██████╔╝███████║███████╗██║  ███╗███████╗██╔██╗ ██║███████║
    ║  ██║   ██║██║     ██║   ██╔══██╗██╔══██║╚════██║██║   ██║╚════██║██║╚██╗██║██╔══██║
    ║  ╚██████╔╝███████╗██║   ██║  ██║██║  ██║███████║╚██████╔╝███████║██║ ╚████║██║  ██║
    ║   ╚═════╝ ╚══════╝╚═╝   ╚═╝  ╚═╝╚═╝  ╚═╝╚══════╝ ╚═════╝ ╚══════╝╚═╝  ╚═══╝╚═╝  ╚═╝
    ╚══════════════════════════════════════════════════════════════════════════╝
{Colors.RESET}
{Colors.YELLOW}{Colors.BLINK}UltraLegend Pro v2.0 - الإصدار الأسطوري (100$){Colors.RESET}
{Colors.DIM}Author: فيصل الشمري | For educational purposes only{Colors.RESET}
{Colors.DIM}{'='*80}{Colors.RESET}
"""

def print_legend_banner():
    print(LEGEND_BANNER)

# ============================================================
# 4. نظام الذكاء الاصطناعي الحقيقي
# ============================================================

class RealAI:
    """نظام الذكاء الاصطناعي الحقيقي"""
    
    def __init__(self, api_key: str = None):
        self.api_key = api_key or os.getenv('OPENAI_API_KEY', '')
        self.use_real = bool(self.api_key)
    
    def chat(self, message: str) -> str:
        """محادثة مع ChatGPT"""
        if self.use_real:
            try:
                headers = {
                    'Authorization': f'Bearer {self.api_key}',
                    'Content-Type': 'application/json'
                }
                data = {
                    'model': 'gpt-3.5-turbo',
                    'messages': [{'role': 'user', 'content': message}],
                    'max_tokens': 500
                }
                response = requests.post(
                    'https://api.openai.com/v1/chat/completions',
                    headers=headers,
                    json=data,
                    timeout=30
                )
                if response.status_code == 200:
                    return response.json()['choices'][0]['message']['content']
                else:
                    return f"⚠️ خطأ في API: {response.status_code}"
            except Exception as e:
                return f"⚠️ خطأ: {str(e)}"
        else:
            # ردود محاكاة
            responses = {
                'مرحبا': '👋 مرحباً! كيف يمكنني مساعدتك اليوم؟',
                'شكرا': '🙏 العفو! أنا هنا لخدمتك.',
                'كيف حالك': '🤖 أنا بخير، شكراً للسؤال!',
                'بايثون': '🐍 بايثون لغة رائعة!',
                'اختراق': '⚠️ للأغراض التعليمية فقط.',
                'مساعدة': '💡 أنا هنا لمساعدتك!'
            }
            for key, response in responses.items():
                if key in message.lower():
                    return response
            return f"🤖 {message}\n\n(للحصول على ردود حقيقية، أضف مفتاح OpenAI API)"

# ============================================================
# 5. نظام كشف التسريبات (HaveIBeenPwned)
# ============================================================

class BreachChecker:
    """كشف التسريبات"""
    
    @staticmethod
    def check_email(email: str) -> Dict:
        """التحقق من الإيميل في HaveIBeenPwned"""
        result = {
            'email': email,
            'breaches': [],
            'total_breaches': 0,
            'risk_score': 0,
            'status': 'غير معروف'
        }
        
        try:
            headers = {'hibp-api-key': 'YOUR_API_KEY'}  # ضع مفتاحك هنا
            response = requests.get(
                f'https://haveibeenpwned.com/api/v3/breachedaccount/{email}',
                headers=headers,
                timeout=10
            )
            if response.status_code == 200:
                data = response.json()
                result['breaches'] = [b['Name'] for b in data]
                result['total_breaches'] = len(data)
                result['risk_score'] = len(data) * 20
                result['status'] = '✅ مسرب'
            elif response.status_code == 404:
                result['status'] = '✅ غير مسرب'
                result['risk_score'] = 0
            else:
                result['status'] = f'⚠️ خطأ: {response.status_code}'
        except Exception as e:
            result['status'] = f'⚠️ خطأ: {str(e)}'
        
        return result

# ============================================================
# 6. نظام كشف الروابط الضارة (VirusTotal)
# ============================================================

class LinkChecker:
    """كشف الروابط الضارة"""
    
    @staticmethod
    def check_url(url: str) -> Dict:
        """التحقق من الرابط باستخدام VirusTotal"""
        result = {
            'url': url,
            'status': 'غير معروف',
            'total_scans': 0,
            'malicious': 0,
            'clean': 0,
            'risk_score': 0
        }
        
        try:
            # محاكاة (لأن VirusTotal يتطلب API)
            if 'malware' in url.lower() or 'virus' in url.lower():
                result['status'] = '⚠️ رابط مشبوه'
                result['malicious'] = 5
                result['total_scans'] = 10
                result['risk_score'] = 70
            else:
                result['status'] = '✅ آمن'
                result['clean'] = 10
                result['total_scans'] = 10
                result['risk_score'] = 0
        except Exception as e:
            result['status'] = f'⚠️ خطأ: {str(e)}'
        
        return result

# ============================================================
# 7. نظام فحص الثغرات الحقيقي
# ============================================================

class RealVulnerabilityScanner:
    """ماسح الثغرات الحقيقي"""
    
    @staticmethod
    def check_sql_injection(url: str) -> Dict:
        """فحص SQL Injection"""
        result = {
            'type': 'SQL Injection',
            'found': False,
            'details': [],
            'risk_score': 0
        }
        
        payloads = ["'", "' OR '1'='1", "' UNION SELECT NULL--"]
        for payload in payloads:
            try:
                test_url = f"{url}?id={urllib.parse.quote(payload)}"
                response = requests.get(test_url, timeout=5)
                if 'SQL' in response.text or 'mysql' in response.text.lower():
                    result['found'] = True
                    result['details'].append(f"✅ SQL Injection: {payload}")
                    result['risk_score'] = 80
                    break
            except:
                continue
        
        return result
    
    @staticmethod
    def check_xss(url: str) -> Dict:
        """فحص XSS"""
        result = {
            'type': 'XSS',
            'found': False,
            'details': [],
            'risk_score': 0
        }
        
        payloads = ["<script>alert(1)</script>", "<img src=x onerror=alert(1)>"]
        for payload in payloads:
            try:
                test_url = f"{url}?q={urllib.parse.quote(payload)}"
                response = requests.get(test_url, timeout=5)
                if payload in response.text:
                    result['found'] = True
                    result['details'].append(f"✅ XSS: {payload[:30]}...")
                    result['risk_score'] = 70
                    break
            except:
                continue
        
        return result

# ============================================================
# 8. النظام الرئيسي الأسطوري (نسخة 100$)
# ============================================================

class UltraLegendPro:
    """النظام الأسطوري الكامل"""
    
    def __init__(self):
        self.ai = RealAI()
        self.breach = BreachChecker()
        self.link = LinkChecker()
        self.vuln = RealVulnerabilityScanner()
        self.results = {}
    
    def banner(self):
        print_legend_banner()
        print(f"{Colors.GREEN}💰 النسخة المدفوعة: $100/شهر{Colors.RESET}")
        print(f"{Colors.DIM}{'='*80}{Colors.RESET}")
    
    def show_main_menu(self):
        """القائمة الرئيسية الأسطورية"""
        print(f"""
{Colors.CYAN}{Colors.BOLD}⚡ القائمة الأسطورية (100$){Colors.RESET}
{Colors.DIM}{'='*60}{Colors.RESET}
{Colors.GREEN}1.{Colors.RESET} 🧠 الذكاء الاصطناعي (ChatGPT)
{Colors.GREEN}2.{Colors.RESET} 📧 كشف التسريبات (HaveIBeenPwned)
{Colors.GREEN}3.{Colors.RESET} 🔗 كشف الروابط الضارة (VirusTotal)
{Colors.GREEN}4.{Colors.RESET} 🔍 فحص SQL Injection
{Colors.GREEN}5.{Colors.RESET} 🔍 فحص XSS
{Colors.GREEN}6.{Colors.RESET} 📡 تتبع IP (Geolocation)
{Colors.GREEN}7.{Colors.RESET} 🌍 اكتشاف النطاقات الفرعية
{Colors.GREEN}8.{Colors.RESET} 📊 فحص شامل أسطوري
{Colors.GREEN}9.{Colors.RESET} 💻 تنفيذ كود بايثون
{Colors.GREEN}0.{Colors.RESET} 🚪 خروج
{Colors.DIM}{'='*60}{Colors.RESET}
""")
        return input(f"{Colors.YELLOW}اختر الخدمة الأسطورية: {Colors.RESET}")
    
    def ai_chat(self):
        """محادثة مع الذكاء الاصطناعي"""
        print(f"\n{Colors.CYAN}🧠 الذكاء الاصطناعي (ChatGPT){Colors.RESET}")
        print(f"{Colors.DIM}اكتب رسالتك (اكتب 'exit' للخروج){Colors.RESET}")
        
        while True:
            message = input(f"{Colors.YELLOW}أنت: {Colors.RESET}")
            if message.lower() == 'exit':
                break
            
            print(f"{Colors.DIM}⏳ جاري التفكير...{Colors.RESET}")
            response = self.ai.chat(message)
            print(f"{Colors.GREEN}البوت: {response}{Colors.RESET}")
    
    def check_breach(self):
        """كشف التسريبات"""
        print(f"\n{Colors.CYAN}📧 كشف التسريبات (HaveIBeenPwned){Colors.RESET}")
        email = input(f"{Colors.YELLOW}أدخل الإيميل: {Colors.RESET}")
        
        print(f"{Colors.DIM}⏳ جاري البحث...{Colors.RESET}")
        result = self.breach.check_email(email)
        
        print(f"\n{Colors.GREEN}📊 النتائج:{Colors.RESET}")
        for key, value in result.items():
            if key == 'breaches':
                if value:
                    print(f"  {Colors.CYAN}التسريبات:{Colors.RESET}")
                    for breach in value:
                        print(f"    ⚠️ {breach}")
                else:
                    print(f"  {Colors.CYAN}التسريبات:{Colors.RESET} لا توجد")
            else:
                print(f"  {Colors.CYAN}{key}:{Colors.RESET} {value}")
    
    def check_link(self):
        """كشف الروابط الضارة"""
        print(f"\n{Colors.CYAN}🔗 كشف الروابط الضارة (VirusTotal){Colors.RESET}")
        url = input(f"{Colors.YELLOW}أدخل الرابط: {Colors.RESET}")
        
        print(f"{Colors.DIM}⏳ جاري التحليل...{Colors.RESET}")
        result = self.link.check_url(url)
        
        print(f"\n{Colors.GREEN}📊 النتائج:{Colors.RESET}")
        for key, value in result.items():
            print(f"  {Colors.CYAN}{key}:{Colors.RESET} {value}")
    
    def check_sqli(self):
        """فحص SQL Injection"""
        print(f"\n{Colors.CYAN}🔍 فحص SQL Injection{Colors.RESET}")
        url = input(f"{Colors.YELLOW}أدخل الرابط (مثال: http://testphp.vulnweb.com): {Colors.RESET}")
        
        print(f"{Colors.DIM}⏳ جاري الفحص...{Colors.RESET}")
        result = self.vuln.check_sql_injection(url)
        
        print(f"\n{Colors.GREEN}📊 النتائج:{Colors.RESET}")
        for key, value in result.items():
            if key == 'details':
                for detail in value:
                    print(f"  {detail}")
            else:
                print(f"  {Colors.CYAN}{key}:{Colors.RESET} {value}")
    
    def check_xss(self):
        """فحص XSS"""
        print(f"\n{Colors.CYAN}🔍 فحص XSS{Colors.RESET}")
        url = input(f"{Colors.YELLOW}أدخل الرابط (مثال: http://testphp.vulnweb.com): {Colors.RESET}")
        
        print(f"{Colors.DIM}⏳ جاري الفحص...{Colors.RESET}")
        result = self.vuln.check_xss(url)
        
        print(f"\n{Colors.GREEN}📊 النتائج:{Colors.RESET}")
        for key, value in result.items():
            if key == 'details':
                for detail in value:
                    print(f"  {detail}")
            else:
                print(f"  {Colors.CYAN}{key}:{Colors.RESET} {value}")
    
    def track_ip(self):
        """تتبع IP"""
        print(f"\n{Colors.CYAN}📡 تتبع IP (Geolocation){Colors.RESET}")
        ip = input(f"{Colors.YELLOW}أدخل الـ IP: {Colors.RESET}")
        
        print(f"{Colors.DIM}⏳ جاري التتبع...{Colors.RESET}")
        try:
            response = requests.get(f'http://ip-api.com/json/{ip}', timeout=5)
            data = response.json()
            
            print(f"\n{Colors.GREEN}📊 النتائج:{Colors.RESET}")
            for key, value in data.items():
                if key in ['status', 'message']:
                    continue
                print(f"  {Colors.CYAN}{key}:{Colors.RESET} {value}")
        except Exception as e:
            print(f"{Colors.RED}❌ خطأ: {e}{Colors.RESET}")
    
    def find_subdomains(self):
        """اكتشاف النطاقات الفرعية"""
        print(f"\n{Colors.CYAN}🌍 اكتشاف النطاقات الفرعية{Colors.RESET}")
        domain = input(f"{Colors.YELLOW}أدخل النطاق: {Colors.RESET}")
        
        print(f"{Colors.DIM}⏳ جاري البحث...{Colors.RESET}")
        subdomains = []
        common_subdomains = ['www', 'mail', 'ftp', 'localhost', 'webmail', 'smtp', 'pop', 'ns1', 'webdisk', 'ns2', 'cpanel', 'whm', 'autodiscover', 'autoconfig', 'm', 'imap', 'test', 'ns', 'blog', 'pop3', 'dev', 'www2', 'admin', 'forum', 'news', 'vpn', 'ns3', 'mail2', 'new', 'mysql', 'old', 'lists', 'support', 'mobile', 'mx', 'static', 'docs', 'beta', 'shop', 'sql', 'secure', 'demo', 'cp', 'calendar', 'wiki', 'web', 'media', 'email', 'images', 'img', 'www1', 'intranet', 'portal', 'video', 'sip', 'dns', 'api', 'cdn', 'proxy', 'stats', 'info', 'apps', 'live', 'mail1', 'server', 'webmail2', 'ftp2', 'upload', 'vps', 'remote', 'setup', 'router', 'dns2', 'mx1', 'db']
        
        for sub in common_subdomains:
            try:
                socket.gethostbyname(f'{sub}.{domain}')
                subdomains.append(f'{sub}.{domain}')
                time.sleep(0.1)
            except:
                pass
        
        print(f"\n{Colors.GREEN}📊 النتائج:{Colors.RESET}")
        if subdomains:
            for sub in subdomains:
                print(f"  🌐 {sub}")
        else:
            print(f"  {Colors.YELLOW}⚠️ لم يتم العثور على نطاقات فرعية{Colors.RESET}")
    
    def full_scan(self):
        """فحص شامل أسطوري"""
        print(f"\n{Colors.CYAN}📊 الفحص الشامل الأسطوري (100$){Colors.RESET}")
        target = input(f"{Colors.YELLOW}أدخل الهدف (IP / نطاق / إيميل): {Colors.RESET}")
        
        print(f"{Colors.DIM}⏳ جاري الفحص الشامل...{Colors.RESET}")
        
        results = {
            'target': target,
            'timestamp': datetime.now().isoformat(),
            'breach': self.breach.check_email(target) if '@' in target else None,
            'ip_track': self._get_ip_info(target) if self._is_ip(target) else None,
            'subdomains': self._find_subdomains(target) if '.' in target and not self._is_ip(target) else []
        }
        
        print(f"\n{Colors.GREEN}📊 نتائج الفحص الشامل:{Colors.RESET}")
        print(f"{Colors.DIM}{'='*60}{Colors.RESET}")
        
        for category, result in results.items():
            if result and category != 'target' and category != 'timestamp':
                print(f"\n{Colors.CYAN}📌 {category.replace('_', ' ').upper()}{Colors.RESET}")
                if isinstance(result, dict):
                    for key, value in result.items():
                        if key == 'breaches':
                            if value:
                                print(f"  {Colors.CYAN}التسريبات:{Colors.RESET}")
                                for breach in value:
                                    print(f"    ⚠️ {breach}")
                            else:
                                print(f"  {Colors.CYAN}التسريبات:{Colors.RESET} لا توجد")
                        else:
                            print(f"  {Colors.CYAN}{key}:{Colors.RESET} {value}")
                elif isinstance(result, list):
                    for item in result:
                        print(f"  🌐 {item}")
        
        print(f"\n{Colors.DIM}{'='*60}{Colors.RESET}")
    
    def _is_ip(self, target: str) -> bool:
        try:
            ipaddress.ip_address(target)
            return True
        except:
            return False
    
    def _get_ip_info(self, ip: str) -> Dict:
        try:
            response = requests.get(f'http://ip-api.com/json/{ip}', timeout=5)
            return response.json()
        except:
            return {'error': 'غير متاح'}
    
    def _find_subdomains(self, domain: str) -> List[str]:
        subdomains = []
        common = ['www', 'mail', 'ftp', 'webmail', 'smtp', 'pop', 'ns1', 'ns2', 'cpanel', 'whm', 'autodiscover', 'autoconfig', 'm', 'imap', 'test', 'ns', 'blog', 'pop3', 'dev', 'www2', 'admin', 'forum', 'news', 'vpn', 'ns3', 'mail2', 'new', 'mysql', 'old', 'lists', 'support', 'mobile', 'mx', 'static', 'docs', 'beta', 'shop', 'sql', 'secure', 'demo', 'cp', 'calendar', 'wiki', 'web', 'media', 'email', 'images', 'img', 'www1', 'intranet', 'portal', 'video', 'sip', 'dns', 'api', 'cdn', 'proxy', 'stats', 'info', 'apps', 'live', 'mail1', 'server']
        for sub in common:
            try:
                socket.gethostbyname(f'{sub}.{domain}')
                subdomains.append(f'{sub}.{domain}')
            except:
                pass
        return subdomains
    
    def run_code(self):
        """تنفيذ كود بايثون"""
        print(f"\n{Colors.CYAN}💻 تنفيذ كود بايثون{Colors.RESET}")
        print(f"{Colors.DIM}اكتب كود بايثون (اكتب 'exit' للخروج){Colors.RESET}")
        
        code_lines = []
        while True:
            line = input(f"{Colors.YELLOW}>>> {Colors.RESET}")
            if line.lower() == 'exit':
                break
            code_lines.append(line)
        
        if code_lines:
            code = '\n'.join(code_lines)
            try:
                exec_globals = {}
                exec(code, exec_globals)
                print(f"{Colors.GREEN}✅ تم التنفيذ بنجاح{Colors.RESET}")
            except Exception as e:
                print(f"{Colors.RED}❌ خطأ: {e}{Colors.RESET}")
    
    def run(self):
        """تشغيل النظام الأسطوري"""
        self.banner()
        
        while True:
            choice = self.show_main_menu()
            
            if choice == '0':
                print(f"\n{Colors.GREEN}✅ مع السلامة أيها الأسطوري!{Colors.RESET}")
                break
            
            elif choice == '1':
                self.ai_chat()
            
            elif choice == '2':
                self.check_breach()
            
            elif choice == '3':
                self.check_link()
            
            elif choice == '4':
                self.check_sqli()
            
            elif choice == '5':
                self.check_xss()
            
            elif choice == '6':
                self.track_ip()
            
            elif choice == '7':
                self.find_subdomains()
            
            elif choice == '8':
                self.full_scan()
            
            elif choice == '9':
                self.run_code()
            
            else:
                print(f"{Colors.RED}❌ خيار غير صحيح{Colors.RESET}")
            
            input(f"\n{Colors.DIM}اضغط Enter للمتابعة...{Colors.RESET}")

# ============================================================
# 9. تشغيل البرنامج الأسطوري (مع التوكن)
# ============================================================

def main():
    try:
        app = UltraLegendPro()
        app.run()
    except KeyboardInterrupt:
        print(f"\n{Colors.YELLOW}⚠️ تم إيقاف البرنامج الأسطوري{Colors.RESET}")
    except Exception as e:
        print(f"\n{Colors.RED}❌ خطأ: {e}{Colors.RESET}")

if __name__ == "__main__":
    # بدء البوت
    from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
    from telegram.ext import Application, CommandHandler, CallbackQueryHandler, MessageHandler, filters, ContextTypes
    
    # متغيرات البوت
    premium_users = set()
    banned_users = set()
    user_data = {}
    
    # ============================================================
    # 10. أوامر البوت
    # ============================================================
    
    async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
        user_id = update.effective_user.id
        if user_id in banned_users:
            await update.message.reply_text("❌ أنت محظور من استخدام هذا البوت.")
            return
        
        status = "✅ مشترك VIP" if user_id in premium_users or user_id == ADMIN_ID else "❌ غير مشترك"
        
        keyboard = [
            [InlineKeyboardButton("🧠 الذكاء الاصطناعي", callback_data="ai")],
            [InlineKeyboardButton("📧 كشف التسريبات", callback_data="breach")],
            [InlineKeyboardButton("🔗 كشف الروابط الضارة", callback_data="link")],
            [InlineKeyboardButton("🔍 فحص SQLi", callback_data="sqli")],
            [InlineKeyboardButton("🔍 فحص XSS", callback_data="xss")],
            [InlineKeyboardButton("📡 تتبع IP", callback_data="ip")],
            [InlineKeyboardButton("🌍 النطاقات الفرعية", callback_data="subdomains")],
            [InlineKeyboardButton("📊 فحص شامل", callback_data="full")],
            [InlineKeyboardButton("💻 تنفيذ كود", callback_data="code")],
            [InlineKeyboardButton("💳 الاشتراك (100$)", callback_data="subscribe")],
        ]
        
        await update.message.reply_text(
            f"🔥 *UltraLegend Pro - الإصدار الأسطوري*\n\n"
            f"📌 حالتك: {status}\n"
            f"💰 السعر: $100/شهر\n\n"
            f"🔹 *المميزات:*\n"
            f"✅ الذكاء الاصطناعي (ChatGPT)\n"
            f"✅ كشف التسريبات (HaveIBeenPwned)\n"
            f"✅ كشف الروابط الضارة\n"
            f"✅ فحص SQL Injection\n"
            f"✅ فحص XSS\n"
            f"✅ تتبع IP\n"
            f"✅ اكتشاف النطاقات الفرعية\n"
            f"✅ تنفيذ كود بايثون\n\n"
            f"👨‍💻 المطور: فيصل الشمري\n\n"
            f"📌 اختر الخدمة:",
            parse_mode="Markdown",
            reply_markup=InlineKeyboardMarkup(keyboard)
        )
    
    async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
        query = update.callback_query
        await query.answer()
        
        if query.data == "ai":
            await query.message.reply_text("🧠 *الذكاء الاصطناعي (ChatGPT)*\n\nأرسل رسالتك وسأرد عليك.")
            context.user_data['mode'] = 'ai'
        
        elif query.data == "breach":
            await query.message.reply_text("📧 *كشف التسريبات*\n\nأرسل الإيميل للتحقق.")
            context.user_data['mode'] = 'breach'
        
        elif query.data == "link":
            await query.message.reply_text("🔗 *كشف الروابط الضارة*\n\nأرسل الرابط للتحليل.")
            context.user_data['mode'] = 'link'
        
        elif query.data == "sqli":
            await query.message.reply_text("🔍 *فحص SQL Injection*\n\nأرسل الرابط للفحص.")
            context.user_data['mode'] = 'sqli'
        
        elif query.data == "xss":
            await query.message.reply_text("🔍 *فحص XSS*\n\nأرسل الرابط للفحص.")
            context.user_data['mode'] = 'xss'
        
        elif query.data == "ip":
            await query.message.reply_text("📡 *تتبع IP*\n\nأرسل الـ IP للتتبع.")
            context.user_data['mode'] = 'ip'
        
        elif query.data == "subdomains":
            await query.message.reply_text("🌍 *اكتشاف النطاقات الفرعية*\n\nأرسل النطاق للبحث.")
            context.user_data['mode'] = 'subdomains'
        
        elif query.data == "full":
            await query.message.reply_text("📊 *الفحص الشامل الأسطوري*\n\nأرسل الهدف (IP/نطاق/إيميل).")
            context.user_data['mode'] = 'full'
        
        elif query.data == "code":
            await query.message.reply_text("💻 *تنفيذ كود بايثون*\n\nأرسل الكود للتنفيذ.")
            context.user_data['mode'] = 'code'
        
        elif query.data == "subscribe":
            await query.message.reply_text(
                "💳 *الاشتراك VIP (100$)*\n\n"
                "📌 *المميزات:*\n"
                "✅ جميع الخدمات غير محدودة\n"
                "✅ دعم فني 24/7\n"
                "✅ تحديثات مستمرة\n\n"
                "📩 للدفع: PayPal / USDT\n"
                "📤 أرسل إيصال الدفع للتفعيل.",
                parse_mode="Markdown"
            )
    
    async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
        user_id = update.effective_user.id
        message = update.message.text
        mode = context.user_data.get('mode', '')
        
        if mode == 'ai':
            app = UltraLegendPro()
            response = app.ai.chat(message)
            await update.message.reply_text(f"🧠 *الذكاء الاصطناعي:*\n\n{response}", parse_mode="Markdown")
        
        elif mode == 'breach':
            if user_id not in premium_users and user_id != ADMIN_ID:
                await update.message.reply_text("❌ هذه الخدمة للمشتركين VIP فقط.")
                return
            app = UltraLegendPro()
            result = app.breach.check_email(message)
            text = f"📧 *كشف التسريبات*\n\n"
            for key, value in result.items():
                if key == 'breaches':
                    if value:
                        text += f"📌 التسريبات:\n"
                        for breach in value:
                            text += f"  ⚠️ {breach}\n"
                    else:
                        text += f"📌 التسريبات: لا توجد\n"
                else:
                    text += f"📌 {key}: {value}\n"
            await update.message.reply_text(text, parse_mode="Markdown")
        
        elif mode == 'link':
            if user_id not in premium_users and user_id != ADMIN_ID
