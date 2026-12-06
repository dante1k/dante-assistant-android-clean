Change one of DANTE's own settings and return its new value. Use exactly a key and a value from settings_list; never guess either. If the option has no choices, use its documented free-text format.

For assistant_name, change it only when the user clearly and explicitly asks DANTE to use a particular name. If the requested name or spelling is ambiguous, ask the user to confirm the exact name before calling settings_set. A casual mention, quotation, or hypothetical name is not authorization to change it. An empty value restores DANTE. After setting it, read settings_list again and report the value actually stored.

Change only what the user asked for. If the user asks for something that is not listed (model, API keys, network access, deleting data), say you cannot do it and point to where they can. After a change, tell the user the new value and anything that only takes effect for later tasks.
