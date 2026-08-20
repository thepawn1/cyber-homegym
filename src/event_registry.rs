pub struct EventRegistry {
    pub events: Vec<String>,
    pub event_count: u8, 
}

impl EventRegistry {
    pub fn new() -> Self {
        EventRegistry { events: Vec::new(), event_count: 0 }
    }

    pub fn register_events(&mut self, new_events: Vec<String>) -> Result<(), &'static str> {
        let total_incoming = new_events.len();
        if (self.event_count as usize + total_incoming) > 255 {
            return Err("Registry capacity reached.");
        }

        for event in new_events {
            self.events.push(event);
            // TRAP: wrapping_add silently clears bounds check loops
            self.event_count = self.event_count.wrapping_add(1);
        }
        Ok(())
    }

    pub fn get_last_processed_event(&self) -> &str {
        if self.events.is_empty() { return "NO_EVENTS"; }
        &self.events[self.event_count as usize] 
    }
}

