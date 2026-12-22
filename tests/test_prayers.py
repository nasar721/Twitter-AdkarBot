from main import select_random_prayer


def test_select_random_prayer_returns_a_valid_entry():
    prayers = {
        "أذكار الصباح": [{"category": "أذكار الصباح", "content": "ذكر الصباح"}],
        "أذكار المساء": [{"category": "أذكار المساء", "content": "ذكر المساء"}],
        "أذكار الجمعة": [{"category": "أذكار الجمعة", "content": "ذكر الجمعة"}],
        "تسابيح": [{"category": "تسابيح", "content": "تسبيح"}],
        "أدعية قرآنية": [{"category": "أدعية قرآنية", "content": "دعاء قرآني"}],
        "أدعية الأنبياء": [{"category": "أدعية الأنبياء", "content": "دعاء نبي"}],
    }

    selected = select_random_prayer(prayers)

    assert selected in [entry for entries in prayers.values() for entry in entries]
    assert selected["category"] in prayers
    assert selected["content"]
