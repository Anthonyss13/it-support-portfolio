# IT Support Portfolio | Anthony Silveira

Dublin-based BSc Computing student with previous IT support experience at Nordika Advanced Engineering. Interests: service desk, application support, troubleshooting and networking.

## Portfolio contents

- **Service desk demo**: a small Python and SQLite application for logging, listing and resolving support tickets, with automated tests.
- **Networking lab notes**: a reproducible Cisco Packet Tracer practice scenario covering VLANs, inter-VLAN routing, EtherChannel, DHCP and verification.

These are practice/demo materials, not production systems or proprietary employer work. The sample service desk project was generated with AI assistance as a starter; review, run and extend it before presenting it as evidence of personal coding ability. All sample data is fictional.

## Run locally

Requires Python 3.10+ and no third-party packages.

```bash
python tickets.py --db demo.db add "Wi-Fi connection issue" --priority high
python tickets.py --db demo.db list
python tickets.py --db demo.db resolve 1
python -m unittest -v
```

See [networking lab](networking-lab.md) for the network configuration and troubleshooting checklist.

## Learning goals

- Use relational data and parameterised SQL safely.
- Keep ticket lifecycle logic separate from the command-line interface.
- Document network configurations and verify behaviour with Cisco IOS show commands.
