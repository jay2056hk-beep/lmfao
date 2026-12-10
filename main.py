"""
main.py
-------
เมนูหลักของโปรแกรม
  1) ดูข้อมูลธาตุ 1 ตัว  -> เลขอะตอม, เวเลนซ์อิเล็กตรอน, การจัดเรียงอิเล็กตรอนแบบย่อ
  2) เปรียบเทียบธาตุ 2 ตัว -> ไอโซโทป / ไอโซโทน / ไอโซบาร์ (ต้องใส่เลขมวลด้วย)
  3) กด x (หรือ 3) เพื่อออกจากโปรแกรม

ใส่ธาตุได้ทั้งสัญลักษณ์ (Fe) ชื่ออังกฤษ (iron) หรือชื่อไทย (เหล็ก)
"""
import sys
import re
import time

from element_module import get_atom_info, compare_nuclides

# รูปแบบ C-12 / C12 / carbon 12 / คาร์บอน-12   และ   12C
PATTERN_NAME_FIRST = re.compile(r"^(.+?)\s*[-_ ]?\s*(\d{1,3})$")
PATTERN_MASS_FIRST = re.compile(r"^(\d{1,3})\s*[-_ ]?\s*(.+)$")


def read_element(prompt):
    """[เมนู 1] วนถามจนกว่าจะกรอกธาตุถูกต้อง (ไม่ต้องใส่เลขมวล)"""
    while True:
        text = input(prompt).strip()
        try:
            return get_atom_info(text)
        except ValueError as error:
            print(f"  X {error}")


def read_nuclide(prompt):
    """[เมนู 2] วนถามจนกว่าจะกรอกธาตุ + เลขมวลถูกต้อง"""
    while True:
        text = input(prompt).strip()

        match = PATTERN_NAME_FIRST.match(text)
        if match:
            name, mass = match.group(1), int(match.group(2))
        else:
            match = PATTERN_MASS_FIRST.match(text)
            if not match:
                print("  X Must have a Mass Number (ex. C-12, Fe56, 14N, คาร์บอน-14)")
                continue
            mass, name = int(match.group(1)), match.group(2)

        try:
            info = get_atom_info(name)
        except ValueError as error:
            print(f"  X {error}")
            continue

        if mass < info["atomic_number"]:
            print(f"  X Mass Number ({mass}) mustn't be less than the Atomic Number ({info['atomic_number']})")
            continue

        return info["symbol"], mass, info


def show_atom(info, mass=None, title=None):
    """แสดงข้อมูลธาตุ 1 ตัว (ถ้าใส่ mass จะแสดงเลขมวลและนิวตรอนด้วย)"""
    name = f"{info['symbol']}-{mass}" if mass else info["symbol"]
    print(f"\n=== {title + ': ' if title else ''}{name} ({info['name_en']}) ===")
    print(f"  Element name (in English)          : {info['name_en']}")
    print(f"  Atomic Number (Z)                 : {info['atomic_number']}")
    if mass:
        print(f"  Mass Number (A)                   : {mass}")
        print(f"  Number of Electrons (n = A - Z)     : {mass - info['atomic_number']}")
    print(f"  Valence Electrons            : {info['valence_electrons']}")
    print(f"  Condensed Electron Configuration  : {info['short_config']}")
    


def show_comparison(sym1, sym2, data):
    """แสดงผลการเปรียบเทียบ"""
    print(f"\n=== Comparison result between {sym1}-{data['a1']} and {sym2}-{data['a2']} ===")
    print(f"  Result : {data['result']}")
    print(f"  Reason  : {data['reason']}")
    print(
        f"  (Isotope: {'Yes' if data['isotope'] else 'No'} | "
        f"Isotone: {'Yes' if data['isotone'] else 'No'} | "
        f"Isobar: {'Yes' if data['isobar'] else 'No'})"
    )
    


def function_1():
    """ฟังก์ชันที่ 1: ข้อมูลธาตุ 1 ตัว"""
    info = read_element("Enter the element (ex. Fe / iron / เหล็ก): ")
    show_atom(info)
    wait()
    
    
def function_2():
    """ฟังก์ชันที่ 2: เปรียบเทียบธาตุ 2 ตัว"""
    print("Enter in this formation 'Element-Atomic Number (ex. C-12, N-14, O-16)")
    sym1, mass1, info1 = read_nuclide("1st Element: ")
    sym2, mass2, info2 = read_nuclide("2nd Element: ")

    show_atom(info1, mass1, "1st Element")
    show_atom(info2, mass2, "2nd Element")
    show_comparison(sym1, sym2, compare_nuclides(sym1, mass1, sym2, mass2))
    wait()
    

def main():
    while True:
        print("=============================")
        print(" Element Explorer")
        print("=============================")
        print(" 1) Atomic Number / Valence Electron / Condensed Electron Configuration")
        print(" 2) Comparing Isotope Isotone Isobar (Between 2 elements)")
        print(" 3) Exit (Press x)")
        choice = input("Choose the menu: ").strip().lower()

        if choice == "1":
            function_1()
        elif choice == "2":
            function_2()
        elif choice in ("x", "3"):
            print("============ End ============")
            break
        else:
            print("   Please choose 1 , 2 or exit")

def wait():
    print("\n=======================")
    print("Do you want to continue?")
    choiceX = input("(y/n) : ").strip().lower()

    if choiceX in ("yes","y"):
        return
    elif choiceX in ('no', 'n'):
        print("============ End ============")
        sys.exit()
    else:
        print("\nPlease type Yes or No.")
        time.sleep(2)
        wait()



if __name__ == "__main__":
    main()
