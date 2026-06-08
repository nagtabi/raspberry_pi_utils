The RaspbyUtils project is a Python library designed to provide a structured and robust framework for developing applications on Raspberry Pi devices. Its core purpose is to simplify common tasks related to hardware interaction, program flow management, and basic network communication.
Key functionalities include:

GPIO Control: Offers abstractions for managing both input (buttons with interrupt-driven or polled detection, including debouncing) and output (controlling pins, including Pulse Width Modulation for dimming LEDs or controlling motors) through the controllers package.

Program Flow Management: Provides utilities in the system package, such as ProgramFlowControl, to manage the execution lifecycle of applications, allowing for graceful waiting, looping, and cleanup, especially useful for event-driven or long-running processes.

Network Communication: Includes a basic TCP socket server in the network package, enabling the Raspberry Pi to receive and respond to network requests, facilitating remote control or data exchange.
In essence, RaspbyUtils aims to abstract away some of the complexities of low-level Raspberry Pi programming, allowing developers to focus on application logic with a set of reusable and well-defined components.
