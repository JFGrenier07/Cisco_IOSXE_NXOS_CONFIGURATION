# Universal Network Configuration Applier

A simple, universal tool for applying network configurations to any CLI-based network device via SSH. This tool supports Cisco IOS, IOS XE, NX-OS, Nokia SROS, and other CLI-based network equipment.

## Features

✅ **Universal Compatibility**: Works with any CLI-based network device
✅ **Raw Output Display**: Shows exactly what the device returns (no parsing or formatting)
✅ **Error Detection**: Automatically detects command errors and prompts for continuation
✅ **Simple Configuration**: Plain text configuration files with device IP and commands
✅ **Interactive Prompts**: Allows skipping failed commands or stopping execution
✅ **Optimized Performance**: Fast command execution with intelligent delays

## Supported Platforms

- **Cisco IOS/IOS XE** (Routers, Switches)
- **Cisco NX-OS** (Nexus Switches)
- **Nokia SROS** (Service Routers)
- **Any CLI-based network device** with SSH access

## Installation

### Prerequisites

- Python 3.6 or higher
- SSH access to target network devices

### Install Dependencies

```bash
pip install -r requirements.txt
```

## Configuration File Format

Create a configuration file with this simple format:

```
<DEVICE_IP_ADDRESS>
<command1>
<command2>
<command3>
...
```

**Example: Cisco IOS Configuration (`ios_example.cfg`)**
```
192.168.1.10
configure terminal
interface GigabitEthernet0/1
description Server Connection
ip address 10.1.1.1 255.255.255.0
no shutdown
exit
exit
```

**Example: Cisco NX-OS Configuration (`nxos_example.cfg`)**
```
192.168.1.20
configure terminal
feature bgp
feature ospf
vrf context DATACENTER
description VRF for datacenter services
exit
exit
```

**Example: Nokia SROS Configuration (`nokia_example.cfg`)**
```
192.168.1.30
configure
interface "port-1/1/1"
description "Server Interface"
port 1/1/1
encap-type dot1q
exit
exit
```

## Usage

### Command Line

```bash
python3 universal_network_configurator.py
```

### Interactive Prompts

The tool will prompt for:
1. **Username**: SSH username for device access
2. **Password**: SSH password (hidden input)
3. **Config file**: Path to your configuration file

### Example Session

```
=== UNIVERSAL NETWORK CONFIGURATOR ===

Username: admin
Password: [hidden]
Config file: nxos_example.cfg
📍 Target device: 192.168.1.20
📝 5 commands to apply

Connecting to 192.168.1.20...
Connected!
switch#
============================================================
APPLYING CONFIGURATION
============================================================
configure terminal
switch(config)# feature bgp
switch(config)# feature ospf
switch(config)# vrf context DATACENTER
switch(config-vrf)# description VRF for datacenter services
switch(config-vrf)# exit
switch(config)# exit
switch#
============================================================
CONFIGURATION COMPLETE
============================================================

Connection closed.
```

## Error Handling

When the tool detects an error, it will pause and ask for your decision:

```
❌ ERROR with: invalid-command
🤔 Continue? (y/N/s=skip):
```

**Options:**
- **y/yes**: Continue with the next command
- **N/no**: Stop execution (default)
- **s/skip**: Skip this command and continue with the next one

## Configuration Examples

### Cisco IOS VLAN Configuration
```
192.168.1.1
configure terminal
vlan 10
name SERVERS
exit
vlan 20
name CLIENTS
exit
interface FastEthernet0/1
switchport mode access
switchport access vlan 10
exit
exit
```

### Cisco NX-OS BGP Configuration
```
192.168.1.2
configure terminal
feature bgp
router bgp 65001
router-id 1.1.1.1
neighbor 10.1.1.2 remote-as 65002
exit
exit
```

### Basic Interface Configuration
```
192.168.1.3
configure terminal
interface GigabitEthernet0/0/1
description Connection to Core Switch
ip address 10.0.0.1 255.255.255.252
no shutdown
exit
exit
```

## Security Considerations

⚠️ **Important Security Notes:**

- Never store passwords in configuration files
- Use strong passwords for device access
- Ensure SSH access is properly secured on target devices
- Test configurations in a lab environment first
- Keep configuration files in secure locations

## Best Practices

1. **Test First**: Always test configurations in a lab environment
2. **Backup**: Take device backups before applying configurations
3. **Small Changes**: Apply configurations in small, manageable chunks
4. **Documentation**: Document what each configuration file does
5. **Version Control**: Store configuration files in version control

## Troubleshooting

### Connection Issues
- Verify device IP address and SSH access
- Check username and password
- Ensure SSH is enabled on target device
- Verify network connectivity

### Command Errors
- Check command syntax for your device platform
- Verify device supports the commands being sent
- Check device privilege level requirements

### Performance Issues
- Large configurations may take time to apply
- Some commands require more processing time
- Network latency affects execution speed

## File Structure

```
.
├── universal_network_configurator.py    # Main application
├── requirements.txt                     # Python dependencies
├── examples/                           # Example configuration files
│   ├── cisco_ios_example.cfg
│   ├── cisco_nxos_example.cfg
│   └── nokia_sros_example.cfg
├── LICENSE                            # MIT License
└── README.md                          # This documentation
```

## Contributing

Contributions are welcome! Please feel free to submit issues, feature requests, or pull requests.

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Author

**Jean-François Grenier**
- GitHub: [@JFGrenier07](https://github.com/JFGrenier07)
- Repository: [Universal_Network_Configurator](https://github.com/JFGrenier07/Universal_Network_Configurator)

## Changelog

### v1.0.0
- Initial release
- Universal network device support
- Raw CLI output display
- Error detection and handling
- Interactive command execution

---

**Disclaimer**: This tool directly applies commands to network devices. Always test in a lab environment first and ensure you have proper backups before using in production.