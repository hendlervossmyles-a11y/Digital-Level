This project's goal is to create a digital leveling system. The traditional bubble level, while still useful,
can be electronically improved upon. MEMS accelerometers are perfect for this function because they get
the best of both worlds; analog mechanisms with computational precision. Using the CPX accelerometer
pitch and roll can both be calculated. With the CPX able to house, both the measurement tool and LEDs.
The CPX is the perfect device to use the purpose of a level which needs to be portable and easy to use.
The Circuit Playground Express (CPX) is responsible for executing all core functions of the system,
including measurements, calculations, and output. NeoPixel LEDs will be a visual replacement for the
traditional level’s bubble. Each LED will use color thresholds with three distinct zones. Green signals
near-level alignment. Yellow signals a small deviation. Red signals an relative extreme deviation. The A
button on the CPX will be used as a trigger a recalibration function, allowing a new reference point to be
used. However, the introduction of threshold boundaries introduced instability. This instability took the
form of rapid LED oscillation, that happened near transitional angle boundaries. Using averaging
algorithms would help stabilize future hardware iterations. The system ended up succeeding, and all of
the design objectives were met; the code and MEMS sensors worked as intended. This compact hardware
is a surprisingly robust leveling system. This project proves that digital tools can be used to displace
traditional analog tools, while also providing multiple quality of life and ease of use features


The 2D digital level device demonstrates the practical use of MEMS sensor integration into everyday 
devices. The system uses the onboard accelerometer to determine pitch and roll angles and these 
communicate results through a simple LED interface (NeoPixels). The color coded NeoPixel LEDs do a 
good job of providing intuitive feedback, allowing the user to quickly assess the devices' orientation 
without needing a numerical display during its operation. The added recalibration feature using Button A
on the CPX enhances the flexibility and usability of the device in many orientations. This system allows 
measurements relative to a user set reference, something that cannot be done with an analog level device.
This improves the devices' usability across varied real-world conditions and applications. The system 
performs well; however, future improvements are possible for increased stability. Making use of a 
filtering technique like averaging would reduce visual instability on the device. This improvement would 
improve stability near threshold boundaries and reduce rapid switching behavior in LED outputs. 
Furthermore, adding numerical output through a display or using the serial monitor could improve the 
devices' precision. This would support more advanced use cases. Additional enhancements could include 
integrating more wireless communication features for expanded functionality. For instance audio cues 
could be implemented as an output insted of the curernt visual solution. Expanding the LED system could 
improve resolution feedback for users. Additionally, the device would need a local power source or 

battery, as the device functions now a wire is required which can be a significant issue on some potential 
use cases. This project shows how traditional leveling tools can be improved using digital technology 
effectively. If produced on a large scale, this device has the capability to completely replace the 
traditional bubble-based level. The system offers a compact, reliable, and user-friendly solution for 
measuring orientation in real ti
