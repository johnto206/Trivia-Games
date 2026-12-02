from gpiozero import LED, Buzzer
from time import sleep

# BCM GPIO pin numbers.
# Confirm these match the physical wiring before running the game.
LED_PIN = 17
BUZZER_PIN = 27

led = LED(LED_PIN)
buzzer = Buzzer(BUZZER_PIN)


def led_on():
    """Turn the green LED on."""
    led.on()


def led_off():
    """Turn the green LED off."""
    led.off()


def buzzer_on():
    """Turn the buzzer on."""
    buzzer.on()


def buzzer_off():
    """Turn the buzzer off."""
    buzzer.off()


def test_hardware():
    """Test the LED and buzzer separately."""
    print("Testing LED...")
    led.on()
    sleep(1)
    led.off()

    sleep(0.5)

    print("Testing buzzer...")
    buzzer.on()
    sleep(0.5)
    buzzer.off()

    print("Hardware test complete.")


def show_feedback(correct):
    """Give visual feedback for a correct answer and audio for an incorrect one."""
    if correct:
        led.on()
        sleep(0.5)
        led.off()
    else:
        buzzer.on()
        sleep(0.3)
        buzzer.off()


def close_hardware():
    """Release GPIO resources."""
    led.off()
    buzzer.off()
    led.close()
    buzzer.close()
