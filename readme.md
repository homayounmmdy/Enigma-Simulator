# Enigma Simulator

A Python simulation of the WWII German Enigma machine. Including rotors, reflector, daily key sheets, known plaintext attacks, and (coming soon) plugboard support.

## 📖 Want to understand how Enigma works?

**Read the detailed explanation:** [`ENIGMA_EXPLAINED.mdx`](./ENIGMA_EXPLAINED.mdx)

That file covers:
- How rotors scramble letters forward and backward
- The reflector's role
- Rotor stepping (odometer mechanism)
- Visual signal path diagrams
- Plugboard (Steckerbrett)
- Daily key sheets (Paper of Day)
- Known plaintext attack (British cracking method)

## Quick Start

### 1. Generate today's rotor configuration

```bash
python todays_rotors_generators.py
```

This creates: `todays_rotors_state.enigma`

### 2. Encode/decode a message

Open `enigma_code_decode.py` and set your message:

```python
plaintext = "HELLO WORLD"
```

Then run:

```bash
python enigma_code_decode.py
```

## File Structure

| File | Purpose |
|------|---------|
| `todays_rotors_generators.py` | Generates daily rotor settings |
| `todays_rotors_state.enigma` | Saved rotor configuration file |
| `enigma_code_decode.py` | Main encode/decode script |
| `ENIGMA_EXPLAINED.mdx` | Complete theory + visual diagrams |

## TODO

- [ ] Add plugboard (Steckerbrett) support
- [ ] Add space preservation
- [ ] Support uppercase only
- [ ] Support punctuation

## Requirements

- Python 3.6+
- No external libraries