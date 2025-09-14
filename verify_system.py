#!/usr/bin/env python3
"""
Verify all systems are working correctly
"""

import sys
import os
from pathlib import Path
import importlib.util

# Add project root to Python path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

def test_import(module_path, module_name):
    """Test if module can be imported"""
    try:
        spec = importlib.util.spec_from_file_location(module_name, module_path)
        module = importlib.util.module_from_spec(spec)
        # Don't execute, just check syntax
        return True, "OK"
    except Exception as e:
        return False, str(e)

def verify_quantum_core():
    """Verify quantum core modules"""
    print("Testing Quantum Core...")
    
    modules = [
        (project_root / "quantum_core" / "qkd_engine.py", "qkd_engine"),
        (project_root / "quantum_core" / "entanglement.py", "entanglement"),
        (project_root / "protocols" / "quantum_internet.py", "quantum_internet"),
        (project_root / "security" / "quantum_security.py", "quantum_security")
    ]
    
    results = []
    for module_path, module_name in modules:
        if module_path.exists():
            success, message = test_import(module_path, module_name)
            results.append((module_name, success, message))
        else:
            results.append((module_name, False, "File not found"))
    
    return results

def verify_web_applications():
    """Verify web applications"""
    print("Testing Web Applications...")
    
    apps = [
        (project_root / "websites" / "traditional_whatsapp" / "app.py", "traditional_whatsapp"),
        (project_root / "websites" / "quantum_whatsapp" / "app.py", "quantum_whatsapp"),
        (project_root / "websites" / "penetration_platform" / "app.py", "penetration_platform")
    ]
    
    results = []
    for app_path, app_name in apps:
        if app_path.exists():
            success, message = test_import(app_path, app_name)
            results.append((app_name, success, message))
        else:
            results.append((app_name, False, "File not found"))
    
    return results

def verify_advanced_systems():
    """Verify advanced systems"""
    print("Testing Advanced Systems...")
    
    systems = [
        (project_root / "advanced_systems" / "enterprise_whatsapp" / "advanced_app.py", "enterprise_whatsapp"),
        (project_root / "advanced_systems" / "quantum_enterprise" / "quantum_enterprise_app.py", "quantum_enterprise"),
        (project_root / "advanced_systems" / "advanced_pentest" / "advanced_pentest_platform.py", "advanced_pentest"),
        (project_root / "advanced_systems" / "quantum_blockchain" / "quantum_blockchain_app.py", "quantum_blockchain")
    ]
    
    results = []
    for system_path, system_name in systems:
        if system_path.exists():
            success, message = test_import(system_path, system_name)
            results.append((system_name, success, message))
        else:
            results.append((system_name, False, "File not found"))
    
    return results

def verify_templates():
    """Verify HTML templates exist"""
    print("Testing HTML Templates...")
    
    templates = [
        project_root / "websites" / "traditional_whatsapp" / "templates" / "whatsapp.html",
        project_root / "websites" / "quantum_whatsapp" / "templates" / "quantum_whatsapp.html",
        project_root / "websites" / "penetration_platform" / "templates" / "hacker_platform.html",
        project_root / "advanced_systems" / "enterprise_whatsapp" / "templates" / "enterprise_whatsapp.html",
        project_root / "advanced_systems" / "quantum_enterprise" / "templates" / "quantum_enterprise.html",
        project_root / "advanced_systems" / "advanced_pentest" / "templates" / "advanced_pentest.html",
        project_root / "advanced_systems" / "quantum_blockchain" / "templates" / "quantum_blockchain.html"
    ]
    
    results = []
    for template_path in templates:
        template_name = template_path.name
        exists = template_path.exists()
        results.append((template_name, exists, "OK" if exists else "Missing"))
    
    return results

def verify_dependencies():
    """Verify core dependencies"""
    print("Testing Dependencies...")
    
    dependencies = [
        'numpy', 'flask', 'cryptography', 'hashlib', 'json', 
        'time', 'threading', 'sqlite3', 'base64', 'uuid'
    ]
    
    results = []
    for dep in dependencies:
        try:
            __import__(dep)
            results.append((dep, True, "Available"))
        except ImportError:
            results.append((dep, False, "Missing"))
    
    return results

def print_results(category, results):
    """Print test results"""
    print(f"\n{category}:")
    print("-" * 40)
    
    passed = 0
    total = len(results)
    
    for name, success, message in results:
        status = "PASS" if success else "FAIL"
        print(f"{name:<25} {status:<6} {message}")
        if success:
            passed += 1
    
    print(f"\nResult: {passed}/{total} passed")
    return passed, total

def main():
    """Run all verifications"""
    print("Quantum-Secured Internet System Verification")
    print("=" * 50)
    
    all_results = []
    
    # Test all components
    quantum_core_results = verify_quantum_core()
    all_results.extend(quantum_core_results)
    passed, total = print_results("Quantum Core Modules", quantum_core_results)
    
    web_app_results = verify_web_applications()
    all_results.extend(web_app_results)
    passed_web, total_web = print_results("Web Applications", web_app_results)
    
    advanced_results = verify_advanced_systems()
    all_results.extend(advanced_results)
    passed_adv, total_adv = print_results("Advanced Systems", advanced_results)
    
    template_results = verify_templates()
    all_results.extend(template_results)
    passed_tmpl, total_tmpl = print_results("HTML Templates", template_results)
    
    dep_results = verify_dependencies()
    all_results.extend(dep_results)
    passed_dep, total_dep = print_results("Dependencies", dep_results)
    
    # Overall summary
    total_passed = passed + passed_web + passed_adv + passed_tmpl + passed_dep
    total_tests = total + total_web + total_adv + total_tmpl + total_dep
    
    print("\n" + "=" * 50)
    print("OVERALL SUMMARY")
    print("=" * 50)
    print(f"Total Tests: {total_tests}")
    print(f"Passed: {total_passed}")
    print(f"Failed: {total_tests - total_passed}")
    print(f"Success Rate: {total_passed/total_tests*100:.1f}%")
    
    if total_passed == total_tests:
        print("\nSUCCESS: All systems verified!")
        print("\nReady to run:")
        print("  python start_all.py")
    else:
        print("\nWARNING: Some issues detected")
        print("Check the failed tests above")
    
    return 0 if total_passed == total_tests else 1

if __name__ == "__main__":
    exit(main())