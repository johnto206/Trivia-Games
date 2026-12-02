from gpiozero import LED, TonalBuzzer
from time import sleep

# BCM GPIO pin numbers.
LED_PIN = 20
BUZZER_PIN = 21

# Start the LED off when this module initializes.
led = LED(LED_PIN, initial_value=False)
led.off()

# A passive buzzer needs a changing PWM signal to produce a tone.
buzzer = TonalBuzzer(BUZZER_PIN)
buzzer.stop()


def led_on():
    """Turn the green LED on."""
    led.on()


def led_off():
    """Turn the green LED off."""
    led.off()


def buzzer_on():
    """Play a tone on the passive buzzer."""
    buzzer.play(440)


def buzzer_off():
    """Stop the passive buzzer."""
    buzzer.stop()


def test_hardware():
    """Test the LED and passive buzzer separately."""
    print("Testing LED on GPIO", LED_PIN)
    led.on()
    sleep(1)
    led.off()

    sleep(0.5)

    print("Testing passive buzzer on GPIO", BUZZER_PIN)
    buzzer.play(440)
    sleep(0.5)
    buzzer.stop()

    print("Hardware test complete.")


def show_feedback(correct):
    """Flash the LED for a correct answer; play a tone for an incorrect one."""
    led.off()
    buzzer.stop()

    if correct:
        for i in range(3):
            led.on()
            sleep(0.2)
            led.off()
            sleep(0.2)
    else:
        buzzer.play(440)
        sleep(0.3)
        buzzer.stop()


def close_hardware():
    """Turn off outputs and release GPIO resources."""
    led.off()
    buzzer.stop()
    led.close()
    buzzer.close()
