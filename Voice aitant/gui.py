import customtkinter as ctk
from PIL import Image
import threading
import pygame
import time

from speech_engine import listen
from command_processor import process_command

# Theme
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")


class VoiceAssistantGUI:

    def __init__(self):

        pygame.mixer.init()
        pygame.mixer.music.load("assets/startup.mp3")
        pygame.mixer.music.play()

        self.root = ctk.CTk()

        self.root.title("Mini Jarvis")

        self.root.geometry("700x750")

        self.root.configure(fg_color="#0f172a")

        # =========================
        # Avatar
        # =========================

        image = ctk.CTkImage(
            light_image=Image.open("assets/jarvis.png"),
            size=(140, 140)
        )

        self.avatar = ctk.CTkLabel(
            self.root,
            image=image,
            text=""
        )

        self.avatar.pack(pady=10)

        # =========================
        # Title
        # =========================

        self.title_label = ctk.CTkLabel(
            self.root,
            text="Mini Jarvis",
            font=("Orbitron", 36, "bold")
        )

        self.title_label.pack(pady=10)

        # =========================
        # Status
        # =========================

        self.status_label = ctk.CTkLabel(
            self.root,
            text="Assistant Idle",
            font=("Arial", 18),
            text_color="green"
        )

        self.status_label.pack(pady=10)

        # =========================
        # Output Box
        # =========================

        self.output_box = ctk.CTkTextbox(
            self.root,
            width=550,
            height=300,
            font=("Consolas", 16),
            corner_radius=15,
            border_width=2,
            border_color="#00ffff"
        )

        self.output_box.pack(pady=20)

        # =========================
        # Listen Button
        # =========================

        self.listen_button = ctk.CTkButton(
            self.root,
            text="🎤 Start Listening",
            width=250,
            height=60,
            font=("Arial", 20, "bold"),
            corner_radius=20,
            fg_color="#2563eb",
            hover_color="#1d4ed8",
            command=self.start_listening
        )

        self.listen_button.pack(pady=20)

        # =========================
        # Run App
        # =========================

        self.root.mainloop()

    # ===================================
    # Update Output
    # ===================================

    def update_output(self, text):

        self.output_box.insert("end", text + "\n\n")

        self.output_box.see("end")

    # ===================================
    # Assistant Task
    # ===================================

    def assistant_task(self):

        # =========================
        # Listening State
        # =========================

        self.status_label.configure(
            text="Listening...",
            text_color="cyan"
        )

        self.listen_button.configure(
            fg_color="#00ffff",
            hover_color="#00cccc",
            text="🎙 Listening..."
        )

        self.root.update()

        command = listen()

        # =========================
        # Process Command
        # =========================

        if command:

            self.update_output(f"You: {command}")

            # Processing UI
            self.status_label.configure(
                text="Processing...",
                text_color="orange"
            )

            self.listen_button.configure(
                fg_color="#f59e0b",
                hover_color="#d97706",
                text="⚡ Processing..."
            )

            self.root.update()

            response = process_command(command)

            # Exit command
            if response == "EXIT":

                self.update_output(
                    "Assistant: Goodbye"
                )

                self.root.quit()

                return

            # Assistant response
            self.update_output(
                f"Assistant: {response}"
            )

            # Success UI
            self.listen_button.configure(
                fg_color="#22c55e",
                hover_color="#16a34a",
                text="✅ Done"
            )

            self.root.update()

            time.sleep(1)

        # =========================
        # Reset UI
        # =========================

        self.listen_button.configure(
            fg_color="#2563eb",
            hover_color="#1d4ed8",
            text="🎤 Start Listening"
        )

        self.status_label.configure(
            text="Assistant Idle",
            text_color="green"
        )

        self.root.update()
    # ===================================
    # Start Listening
    # ===================================

    def start_listening(self):

        print("Button clicked")

        # Play listening sound
        pygame.mixer.music.load("assets/listening.mp3")
        pygame.mixer.music.play()

        self.status_label.configure(
            text="Listening...",
            text_color="cyan"
        )

        self.root.update()

        self.assistant_task()


if __name__ == "__main__":

    VoiceAssistantGUI()