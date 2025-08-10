from audiocraft.models import musicgen
from audiocraft.data.audio import audio_write
import os

def generate_audio(prompt):
    # Load MusicGen model
    model = musicgen.MusicGen.get_pretrained('facebook/musicgen-small')
    model.set_generation_params(duration=10)  # seconds

    # Clean prompt for filename
    descriptive_name = prompt.replace(" ", "_").lower()
    output_dir = "outputs"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, f"{descriptive_name}.wav")

    # Generate waveform
    waveform = model.generate([prompt], progress=True)

    # Save audio
    audio_write(output_path[:-4], waveform[0].cpu(), model.sample_rate)

    return output_path
