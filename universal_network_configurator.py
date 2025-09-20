#!/usr/bin/env python3
"""
Universal Network Configuration Applier

A simple, universal tool for applying network configurations to any CLI-based network device.
Supports Cisco IOS, IOS XE, NX-OS, Nokia SROS, and other CLI-based network equipment.

Features:
- Raw CLI output display (exactly as if typing commands manually)
- Error detection with continuation prompts
- Universal compatibility with any network device
- Simple configuration file format (IP on first line, then commands)

Author: Jean-François Grenier
License: MIT
"""

import paramiko
import re
import sys
import os
import time
from getpass import getpass
from datetime import datetime

class UniversalNetworkConfigurator:
    def __init__(self):
        self.ssh_client = None
        self.shell = None
        self.device_ip = None
        self.username = None
        self.password = None
        self.config_file = None
        self.config_lines = []

    def get_inputs(self):
        """Get user inputs for device connection and configuration file"""
        print("=== UNIVERSAL NETWORK CONFIGURATOR ===\n")

        self.username = input("Username: ").strip()
        self.password = getpass("Password: ").strip()
        self.config_file = input("Config file: ").strip()

        if not os.path.exists(self.config_file):
            print(f"❌ File {self.config_file} not found!")
            sys.exit(1)

    def load_config(self):
        """Load configuration file and extract device IP and commands"""
        with open(self.config_file, 'r') as f:
            lines = f.readlines()

        # First line = IP address
        self.device_ip = lines[0].strip()
        print(f"📍 Target device: {self.device_ip}")

        # Rest = configuration commands
        self.config_lines = [line.rstrip() for line in lines[1:] if line.strip()]
        print(f"📝 {len(self.config_lines)} commands to apply\n")

    def connect(self):
        """Establish SSH connection to target device"""
        try:
            print(f"Connecting to {self.device_ip}...")
            self.ssh_client = paramiko.SSHClient()
            self.ssh_client.set_missing_host_key_policy(paramiko.AutoAddPolicy())

            self.ssh_client.connect(
                hostname=self.device_ip,
                username=self.username,
                password=self.password,
                timeout=10
            )

            # Interactive shell
            self.shell = self.ssh_client.invoke_shell()
            self.shell.settimeout(1)

            # Wait for initial prompt
            time.sleep(1)
            initial_output = self.shell.recv(2048).decode('utf-8')
            print(f"Connected!\n{initial_output}")

        except Exception as e:
            print(f"❌ Connection error: {e}")
            sys.exit(1)

    def send_command(self, command, validate=False):
        """Send command to device and display raw output"""
        # Send command
        self.shell.send(command + '\n')

        # Optimized delay based on command type
        if command.startswith('show'):
            time.sleep(0.1)  # Show commands are faster
        else:
            time.sleep(0.15)  # Config commands need slightly more time

        # Read response with optimized timeout
        output = ""
        max_attempts = 20  # Prevent infinite loops
        attempts = 0

        while attempts < max_attempts:
            try:
                chunk = self.shell.recv(2048).decode('utf-8')  # Larger buffer
                output += chunk
                # Detect various prompts efficiently
                if (chunk.endswith('# ') or
                    '(config)# ' in chunk or '(config-' in chunk and ')# ' in chunk):
                    break
                attempts += 1
            except:
                break

        # Check for errors
        has_error = self.check_for_errors(output)

        if validate:
            return output, has_error

        # Display exactly what the device returns
        print(output, end='')

        return output, has_error

    def check_for_errors(self, output):
        """Check if output contains error messages"""
        error_patterns = [
            r'% Invalid command',
            r'% Incomplete command',
            r'% Ambiguous command',
            r'ERROR:',
            r'% Configuration failed',
            r'% Syntax error',
            r'% Object not found',
            r'% Access denied'
        ]

        for pattern in error_patterns:
            if re.search(pattern, output, re.IGNORECASE):
                return True
        return False


    def apply_config(self):
        """Apply configuration commands line by line"""
        print("=" * 60)
        print("APPLYING CONFIGURATION")
        print("=" * 60)

        for line in self.config_lines:
            line = line.strip()
            if line:
                output, has_error = self.send_command(line)

                if has_error:
                    print(f"\n❌ ERROR with: {line}")
                    response = input("🤔 Continue? (y/N/s=skip): ").strip().lower()
                    if response in ['n', 'no', 'non']:
                        print("❌ Stopped by user")
                        break
                    elif response in ['s', 'skip']:
                        print("⏭️  Skipped, continuing...")
                        continue

        print("\n" + "=" * 60)
        print("CONFIGURATION COMPLETE")
        print("=" * 60)


    def disconnect(self):
        """Close SSH connection"""
        if self.ssh_client:
            self.ssh_client.close()
            print("\nConnection closed.")

    def run(self):
        """Main execution function"""
        try:
            self.get_inputs()
            self.load_config()
            self.connect()
            self.apply_config()

        except KeyboardInterrupt:
            print("\n❌ Interrupted by user")
        except Exception as e:
            print(f"❌ Error: {e}")
        finally:
            self.disconnect()

if __name__ == "__main__":
    configurator = UniversalNetworkConfigurator()
    configurator.run()