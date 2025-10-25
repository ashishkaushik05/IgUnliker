# Instagram Auto-Unliker

A Python script to automatically unlike previously liked Instagram posts in bulk.

## Description

This script uses the `instagrapi` library to authenticate with Instagram and systematically unlike posts that you have previously liked. It includes built-in rate limiting and error handling to avoid triggering Instagram's spam detection.

## Features

- ✅ Bulk unlike Instagram posts
- ✅ Automatic rate limiting with random delays (2-5 seconds)
- ✅ Progress tracking with timestamps
- ✅ Error handling and recovery
- ✅ Detailed logging of all operations

## Requirements

- Python 3.6+
- `instagrapi` library

## Installation

1. Install the required package:
```bash
pip install instagrapi
```

2. Update the script with your credentials:
```python
cl.login("your_username", "your_password")
```

## Usage

Run the script:
```bash
python IgUnliker.py
```

The script will:
1. Log in to your Instagram account
2. Fetch up to 100 of your most recently liked posts
3. Unlike each post one by one with random delays
4. Display progress and status messages

## Configuration

You can adjust the following parameters in the script:

- **Amount of posts to fetch**: Change `amount=100` in `cl.liked_medias(amount=100)`
- **Delay range**: Modify `random.uniform(2, 5)` to change the delay between unlikes
- **Error recovery delay**: Change `time.sleep(10)` for different error handling delays

## Sample Output

```
[10:30:15] Starting Instagram login process...
[10:30:17] Login successful.
[10:30:18] Fetching list of liked posts (this may take a few seconds)...
[10:30:20] Fetched 100 liked posts.
[10:30:20] [1/100] Attempting to unlike post: 1234567890
[10:30:21] [1/100] Successfully unliked post: 1234567890
[10:30:21] Sleeping for 3.42 seconds to avoid rate limits...
...
[10:45:30] All possible posts processed.
```

## Important Notes

⚠️ **Use Responsibly**: 
- Instagram has rate limits. The script includes delays to avoid triggering spam detection.
- Using automation tools may violate Instagram's Terms of Service.
- Use at your own risk.

## Troubleshooting

**Login Failed**: 
- If using 2FA, you may need to generate an app password
- Instagram may block automated logins - try waiting a few hours

**Rate Limiting**:
- If you encounter errors, increase the delay between requests
- Reduce the `amount` parameter to process fewer posts at once

**No Liked Posts Found**:
- You may not have any liked posts
- Instagram API might not return older liked posts

## License

This project is for educational purposes only. Use responsibly and in accordance with Instagram's Terms of Service.

## Disclaimer

This tool is provided as-is without any warranties. The author is not responsible for any account restrictions, bans, or other consequences resulting from the use of this script.
