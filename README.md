# uhhhhh discord ummmm message logger uh selfbot buzzword buzzword b2b saas ai startup ummm
- this is most definitely against discord tos, i'm not responsible if your account gets banned. use burner accounts and a vpn.
- uses [https://github.com/dolfies/discord.py-self](https://github.com/dolfies/discord.py-self)
## Requirements
- the discord account you're using **must** be able to access the channels you want to log
- obtain your discord token (**BOT TOKENS DO NOT WORK**)
> tl;dr, login to discord browser, open network tab in devtools, send a message, check the message request, copy "Authorization: xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx" from the request headers
- Docker (optional)
## Usage
- copy `config.example.json` to `config.json` and fill in your token, webhook, and channel IDs
- if you're using docker, run `docker build -t discord-logger-selfbot .` then `docker run -d discord-logger-selfbot`
- if you're running the script directly, install the dependencies in `requirements.txt` then run `python3 main.py`
