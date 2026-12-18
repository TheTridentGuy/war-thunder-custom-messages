import pathlib
import re
import json


wt_path = pathlib.Path("~/.local/share/Steam/steamapps/common/War Thunder/").expanduser()
config_path = wt_path / pathlib.Path("config.blk")
lang_path = wt_path / pathlib.Path("lang/")


with open(config_path, "r+") as f:
    config = f.read()
    if not "testLocalization:b=yes" in config:
        config = re.sub(r"(.*debug{)((?<=debug{).*)", r"\1\n  testLocalization:b=yes\2", config, flags=re.DOTALL)
        f.seek(0)
        f.write(config)
        f.truncate()
        print(f"Modified {config_path} to enable localization...")
    else:
        print("Localization already enabled...")


if lang_path.is_dir():
    with open("messages.json", "r") as f:
        files = json.load(f)
    for file, messages in files.items():
        file = lang_path / file
        print(f"Editing {file}...")
        with open(file, "r+") as f:
            menu_csv = f.read()
            for key, value in messages.items():
                menu_csv = re.sub(rf"""(?<={key}\";\")[^\"]+""", value, menu_csv)
                print(f"Set {key} text to \"{value}\"...")
            f.seek(0)
            f.write(menu_csv)
            f.truncate()
        print("Wrote updated CSV.")
else:
    print("Localization folder not found, restart client to generate it.")
