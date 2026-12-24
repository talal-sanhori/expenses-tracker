# -*- coding: utf-8 -*-
"""
برنامج مصاريف بسيط بالعربي — مشروع سنهوري
ما يحتاج أي مكتبات خارجية، بس بايثون.
"""
import json
import os

FILE = "expenses.json"


def load_expenses():
    """يقرأ المصاريف المحفوظة من الملف، وإذا ما في ملف يرجع قاموس فاضي."""
    try:
        with open(FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return {}
    except ValueError:
        print("الملف تلفان، بنبدأ من جديد")
        return {}


def save_expenses(expenses):
    """يحفظ المصاريف في الملف."""
    with open(FILE, "w", encoding="utf-8") as f:
        json.dump(expenses, f, ensure_ascii=False, indent=2)


def add_expense(expenses):
    name = input("اسم المصروف: ").strip()
    if not name:
        print("لازم تكتب اسم")
        return
    try:
        amount = float(input("المبلغ: "))
    except ValueError:
        print("المبلغ لازم يكون رقم")
        return
    if amount <= 0:
        print("المبلغ لازم يكون أكبر من صفر")
        return
    expenses[name] = expenses.get(name, 0) + amount
    save_expenses(expenses)
    print("تمت الإضافة ✅")


def show_all(expenses):
    if not expenses:
        print("ما في مصاريف مسجلة")
        return
    print("\n--- كل المصاريف ---")
    for name, amount in expenses.items():
        print(f"{name}: {amount:,.2f}")
    print("-------------------\n")


def show_total(expenses):
    total = sum(expenses.values())
    print(f"المجموع: {total:,.2f}")


def delete_expense(expenses):
    name = input("اسم المصروف اللي تريد تحذفه: ").strip()
    if name in expenses:
        del expenses[name]
        save_expenses(expenses)
        print("تم الحذف")
    else:
        print("ما لقيت المصروف ده")


def main():
    expenses = load_expenses()
    print("💰 برنامج المصاريف — أهلاً بيك")
    while True:
        print("\n1) إضافة مصروف")
        print("2) عرض الكل")
        print("3) المجموع")
        print("4) حذف مصروف")
        print("5) خروج")
        choice = input("اختر: ").strip()
        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            show_all(expenses)
        elif choice == "3":
            show_total(expenses)
        elif choice == "4":
            delete_expense(expenses)
        elif choice == "5":
            save_expenses(expenses)
            print("مع السلامة 👋")
            break
        else:
            print("اختيار غير صحيح")


if __name__ == "__main__":
    main()
