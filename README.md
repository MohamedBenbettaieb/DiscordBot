# 🤖 Encouragement Discord Bot

A friendly Discord bot that spreads positivity, inspiration, and encouragement! This bot automatically detects when users might be feeling down and responds with uplifting messages. It also provides inspirational quotes, compliments, and fun facts on demand.

## ✨ Features

- **Automatic Encouragement**: Detects sad words in messages and responds with encouragement
- **Inspirational Quotes**: Fetches random quotes from ZenQuotes API
- **Random Compliments**: Brightens someone's day with a kind compliment
- **Fun Facts**: Shares interesting trivia to lighten the mood
- **Custom Encouragements**: Users can add, list, and delete custom encouragement messages
- **Persistent Storage**: All custom encouragements are saved and persist between bot restarts
- **Toggle Responses**: Enable or disable automatic sad word detection
- **Help Command**: Easy-to-use help menu showing all available commands

## 📋 Prerequisites

- Python 3.8 or higher
- Discord Bot Token (from Discord Developer Portal)
- pip (Python package manager)

## 🚀 Installation

1. **Clone or download this repository**

2. **Install required packages**:
   ```bash
   pip install discord.py python-dotenv requests
   ```

3. **Create a Discord Bot**:
   - Go to [Discord Developer Portal](https://discord.com/developers/applications)
   - Click "New Application" and give it a name
   - Go to the "Bot" section and click "Add Bot"
   - Under "Privileged Gateway Intents", enable **Message Content Intent**
   - Copy your bot token

4. **Set up environment variables**:
   - Create a `.env` file in the project directory
   - Add your bot token:
     ```
     TOKEN=your_bot_token_here
     ```

5. **Invite the bot to your server**:
   - In Developer Portal, go to OAuth2 → URL Generator
   - Select scopes: `bot`
   - Select permissions: `Send Messages`, `Read Messages/View Channels`
   - Copy the generated URL and open it in your browser to invite the bot

## 🎮 Usage

### Starting the Bot

Run the bot using:
```bash
python main.py
```

### Commands

| Command | Description |
|---------|-------------|
| `$help` | Display all available commands |
| `$inspire` | Get a random inspirational quote |
| `$compliment` | Receive a random compliment |
| `$fact` | Learn a fun fact |
| `$new <message>` | Add a custom encouragement message |
| `$list` | Show all encouragement messages with indices |
| `$del <index>` | Delete an encouragement by its index number |
| `$responding` | Check if automatic sad word detection is enabled |
| `$responding on` | Enable automatic encouragement responses |
| `$responding off` | Disable automatic encouragement responses |

### Examples

**Adding a custom encouragement**:
```
$new You're doing amazing! Keep it up!
```

**Viewing all encouragements**:
```
$list
```

**Removing an encouragement**:
```
$del 2
```

**Getting inspiration**:
```
$inspire
```

**Disabling auto-responses**:
```
$responding off
```

## 📁 File Structure

```
DiscordBotDev/
│
├── main.py                    # Main bot code
├── .env                       # Environment variables (not in git)
├── encouragements.json        # Stored custom encouragements (auto-generated)
├── settings.json              # Bot settings (auto-generated)
├── README.md                  # This file
└── .gitignore                 # Git ignore file
```

## 🔒 Security

- **Never share your bot token** - Keep your `.env` file private
- Add `.env` to `.gitignore` to prevent accidentally committing it:
  ```
  .env
  *.json
  __pycache__/
  ```

## 🛠️ Configuration

### Sad Words Detection

The bot detects these words by default:
- sad
- depressed
- unhappy
- angry
- miserable
- depressing

You can modify the `sad_words` list in `main.py` to add or remove trigger words.

### Default Encouragements

The bot starts with these default encouragements:
- "Cheer up!"
- "Hang it there!"
- "You are a great person!"

Users can add more using the `$new` command.

## 🐛 Troubleshooting

**Bot doesn't respond to messages**:
- Make sure "Message Content Intent" is enabled in Discord Developer Portal
- Check that the bot has proper permissions in your server

**"Module not found" error**:
- Install missing packages: `pip install discord.py python-dotenv requests`

**Bot token error**:
- Verify your `.env` file exists and contains the correct token
- Make sure there are no extra spaces or quotes around the token

**Quote API not working**:
- Check your internet connection
- The ZenQuotes API may have rate limits; wait a few minutes and try again

## 🤝 Contributing

Feel free to fork this project and add your own features! Some ideas:
- Add more quote APIs
- Implement user-specific mood tracking
- Add scheduled daily affirmations
- Create a point/reward system for positive interactions
- Add admin-only commands for server moderation

## 📝 License

This project is open source and available for personal and educational use.

## 🙏 Credits

- Quotes provided by [ZenQuotes API](https://zenquotes.io/)
- Built with [discord.py](https://discordpy.readthedocs.io/)

## 📧 Support

If you encounter any issues or have questions, feel free to open an issue on the repository.

---

**Made with ❤️ to spread positivity and encouragement!**
