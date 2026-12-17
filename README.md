# The Chrome Theme of Aaargh

A custom Chrome theme inspired by *Monty Python and the Holy Grail*.

![The theme with vertical tabs](docs/screenshots/preview.png)

## Features

- The Legendary Black Beast of Aaargh guards the bottom of your vertical tabs
- The Grail shines through the clouds at the end of the toolbar
- A castle, a monk and a sunset with legs on the new tab page
- Dark green frame with parchment-coloured text, with images for standard and HiDPI screens

It only changes how Chrome looks: no scripts and no permissions. The beast is a purely cartoon peril.

## Requirements

- Google Chrome on a computer. The theme uses Manifest V3.
- Vertical tabs, if you want to see the beast: the frame artwork is drawn for the tall side panel.

## Install

```bash
git clone https://github.com/rafalohmann/the-chrome-theme-of-aaargh.git
```

1. Open `chrome://extensions` and turn on **Developer mode**.
2. Click **Load unpacked** and select the `the-chrome-theme-of-aaargh` folder.

Keep the folder where it is, because Chrome loads the theme from there.

### Uninstall

Run away! Or open `chrome://settings/appearance` and reset the theme to default.

## Repository layout

```
├── manifest.json         theme colours and images
├── images/               images the theme uses
│   ├── frame1x.png, frame2x.png       window frame with the beast
│   ├── toolbar1x.png, toolbar2x.png   clouds and the Grail
│   └── sunset.png                     new tab page background
├── art/                  larger source images for the frame and toolbar
└── docs/screenshots/     image used in this README
```

## Development

After changing `manifest.json` or an image, load the folder again with **Load unpacked**. Chrome writes a `Cached Theme.pak` file into the folder; git ignores it.

## Why "Aaargh"?

It is what the last words of Joseph of Arimathea say, carved in the Cave of Caerbannog. He must have died while theming it.

## License

The theme's own files are licensed under the [MIT License](LICENSE). That license does **not** cover Monty Python artwork, characters or other material belonging to its owners.

## Legal Notice

This project is a **fan-made Chrome theme** based on *Monty Python and the Holy Grail*.  
I do **not** hold any rights over Monty Python, the film, or any related characters or content.  
The creator of this theme cannot be held liable for any legal or distribution issues regarding the use of these references.
