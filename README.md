# The Chrome Theme of Aaargh

A custom Chrome theme inspired by *Monty Python and the Holy Grail*.

![The theme with vertical tabs](docs/screenshots/preview.png)

## Features

- The Legendary Black Beast of Aaargh guards the bottom of your vertical tabs
- The Grail shines through the clouds in the top-right corner of the toolbar
- Built for your window size, so the Grail and the beast sit where they should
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

1. Pick the folder in `themes/` that matches your maximized Chrome window, or [build one](#other-window-sizes).
2. Open `chrome://extensions` and turn on **Developer mode**.
3. Click **Load unpacked** and select that folder.

Keep the folder where it is, because Chrome loads the theme from there.

### Other window sizes

Chrome places theme images from the top-left corner of the window and can't anchor them to the right or bottom. Each version is therefore drawn for one window size. In a smaller window the Grail and the beast get cut off.

1. Maximize Chrome, open the developer tools console on any page and run `outerWidth + "x" + outerHeight`.
2. Build that size with [uv](https://docs.astral.sh/uv/), from the repository folder:

```bash
uv run tools/build.py 1920x1000
```

The result goes into `themes/1920x1000`.

### Uninstall

Run away! Or open `chrome://settings/appearance` and reset the theme to default.

## Repository layout

```
├── themes/1728x998/      ready to load: a maximized window on a 16-inch MacBook Pro
├── theme/                sources for every version
│   ├── manifest.json     theme colours and images
│   ├── frame.png         window frame with the beast
│   ├── toolbar.png       clouds and the Grail
│   └── sunset.png        new tab page background
├── tools/build.py        builds themes/<width>x<height>
├── art/                  larger source images for the frame and toolbar
└── docs/screenshots/     image used in this README
```

## Development

Edit the files in `theme/`, build again, then load the folder again with **Load unpacked**. Chrome writes a `Cached Theme.pak` file into the folder; git ignores it.

## Why "Aaargh"?

It is what the last words of Joseph of Arimathea say, carved in the Cave of Caerbannog. He must have died while theming it.

## License

The theme's own files are licensed under the [MIT License](LICENSE). That license does **not** cover Monty Python artwork, characters or other material belonging to its owners.

## Legal Notice

This project is a **fan-made Chrome theme** based on *Monty Python and the Holy Grail*.  
I do **not** hold any rights over Monty Python, the film, or any related characters or content.  
The creator of this theme cannot be held liable for any legal or distribution issues regarding the use of these references.
