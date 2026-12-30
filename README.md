# Albert Abraham Uploader

An internal tool run by Aconnect Services Ltd (Cyprus). It uploads our own short educational videos about faith and science to our own YouTube channel, Albert&Abraham, and to our own Facebook page.

The tool has one user: the owner of the channel. It is not offered to anyone else, and nobody else can sign in to it.

**[Privacy Policy](PRIVACY.md)** · **[Terms of Service](TERMS.md)**

## How it uses YouTube API Services

| API method | Purpose |
|---|---|
| `videos.insert` | Upload our own video with its title, description and publish time, at most 10 a day |
| `thumbnails.set` | Set the cover image we made for that video |
| `channels.list` | Read the channel's name, to confirm that the right channel is connected |

The upload script is [youtube.py](youtube.py). The one-time sign-in script is [hamta_youtube_nyckel.py](hamta_youtube_nyckel.py).

Contact: info@aconnectservices.com
