// AI author: Codex (OpenAI); thin harness around unmodified MathCAT.
use libmathcat::{get_spoken_text, get_version, set_mathml, set_preference, set_rules_dir};

fn main() -> libmathcat::errors::Result<()> {
    let arguments: Vec<String> = std::env::args().collect();
    if arguments.get(1).map(String::as_str) == Some("--version") {
        println!("{}", get_version());
        return Ok(());
    }
    if arguments.len() != 4 {
        eprintln!("Usage: narration-mathcat-probe LANGUAGE STYLE MATHML");
        std::process::exit(2);
    }
    set_rules_dir("Rules".to_string())?;
    set_preference("Language".to_string(), arguments[1].clone())?;
    set_preference("SpeechStyle".to_string(), arguments[2].clone())?;
    set_mathml(arguments[3].clone())?;
    println!("{}", get_spoken_text()?);
    Ok(())
}
