"""
Phase 1 Test Script - Verify all components
"""

import os
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).parent
sys.path.insert(0, str(PROJECT_ROOT))

print("\n" + "="*70)
print("🧪 JARVIS PHASE 1 - COMPONENT TEST")
print("="*70 + "\n")

# Test 1: Check file structure
print("📁 [TEST 1] Checking file structure...")
required_files = [
    "voice/wake_word_detector.py",
    "voice/voice_command_listener.py",
    "tools/screen_capture.py",
    "tools/browser_automation.py",
    "ui/screen_logger.py",
    "plugins/mcq_solver_phase1.py",
    "run_phase_1.py",
]

all_exist = True
for file in required_files:
    path = PROJECT_ROOT / file
    status = "✅" if path.exists() else "❌"
    print(f"  {status} {file}")
    if not path.exists():
        all_exist = False

print()

# Test 2: Check wake word files
print("🎤 [TEST 2] Checking wake word files...")
wakeword_dir = PROJECT_ROOT / "wakeword"
wake_files = list(wakeword_dir.glob("*.ppn"))
for f in wake_files:
    print(f"  ✅ {f.name}")

if not (wakeword_dir / "what_up_shorty.ppn").exists():
    print("  ❌ what_up_shorty.ppn (MISSING - please add this file)")
else:
    print("  ✅ what_up_shorty.ppn")

print()

# Test 3: Check imports
print("📦 [TEST 3] Checking imports...")
imports_ok = True

try:
    import pvporcupine
    print("  ✅ pvporcupine")
except:
    print("  ❌ pvporcupine")
    imports_ok = False

try:
    import speech_recognition
    print("  ✅ speech_recognition")
except:
    print("  ❌ speech_recognition")
    imports_ok = False

try:
    import openai
    print("  ✅ openai")
except:
    print("  ❌ openai")
    imports_ok = False

try:
    import playwright
    print("  ✅ playwright")
except:
    print("  ❌ playwright")
    imports_ok = False

try:
    import pyautogui
    print("  ✅ pyautogui")
except:
    print("  ❌ pyautogui")
    imports_ok = False

try:
    from PIL import Image
    print("  ✅ PIL (pillow)")
except:
    print("  ❌ PIL (pillow)")
    imports_ok = False

try:
    import sounddevice
    print("  ✅ sounddevice")
except:
    print("  ❌ sounddevice")
    imports_ok = False

print()

# Test 4: Check environment variables
print("⚙️  [TEST 4] Checking environment...")
openai_key = os.getenv("OPENAI_API_KEY")
if openai_key:
    print(f"  ✅ OPENAI_API_KEY set ({openai_key[:10]}...)")
else:
    print(f"  ⚠️  OPENAI_API_KEY not set (required for GPT)")

print()

# Summary
print("="*70)
print("📊 TEST SUMMARY")
print("="*70)

if all_exist and imports_ok:
    print("✅ All tests passed!")
    print("\n🚀 Ready to run Phase 1!")
    print("   Command: python run_phase_1.py")
else:
    print("❌ Some tests failed. Please fix above issues.")
    if not (wakeword_dir / "whats_up_shorty.ppn").exists():
        print("\n📝 ACTION REQUIRED:")
        print(f"   Place 'whats_up_shorty.ppn' in: {wakeword_dir}")

print("\n")
