1# برنامج تخزين الملاحظات

# قائمة لتخزين الملاحظات
notes = []

def add_note():
    note = input("أدخل الملاحظة: ")
    notes.append(note)
    print("تم إضافة الملاحظة.")

def show_notes():
    if not notes:
        print("لا توجد ملاحظات حاليًا.")
    else:
        print("الملاحظات الحالية:")
        for idx, note in enumerate(notes, start=1):
            print(f"{idx}: {note}")

def delete_note():
    show_notes()
    if notes:
        try:
            index = int(input("ادخل رقم الملاحظة لحذفها: ")) - 1
            if 0 <= index < len(notes):
                deleted_note = notes.pop(index)
                print(f"تم حذف الملاحظة: {deleted_note}")
            else:
                print("رقم الملاحظة غير صالح.")
        except ValueError:
            print("يرجى إدخال رقم صحيح.")

def main():
    while True:
        print("\n1. إضافة ملاحظة")
        print("2. عرض الملاحظات")
        print("3. حذف ملاحظة")
        print("4. خروج")
        choice = input("اختر خيار: ")

        if choice == '1':
            add_note()
        elif choice == '2':
            show_notes()
        elif choice == '3':
            delete_note()
        elif choice == '4':
            print("خروج من البرنامج.")
            break
        else:
            print("اختيار غير صالح. حاول مرة أخرى.")
            
main()