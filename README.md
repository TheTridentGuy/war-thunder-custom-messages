# war-thunder-custom-messages
## A little script to make changing kill messages in War Thunder easier.

## Usage:

> ### Disclaimer:
> This script is built for Steam War Thunder on Linux. It can easily be adapted for other clients or operating systems. This software modifies War Thunder's game files, use it at your own risk.

Edit `messages.json` with your preffered custom messages. It is formatted like so:
```json
{
  "file.csv": {
      "name": "message" 
  }
}
```
You can search files in War Thunder's `lang/` folder to find the `name` for any text you want to change. 

Once you're satisfied with your messages, run:
```shell
python3 main.py
```
The first time this runs, it will enable custom localization. Launch your game to generate the `lang/` folder, then run it again to edit in your custom messages.
