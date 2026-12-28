export async function loadTopics(){const response=await fetch("./data/topics.json");if(!response.ok)throw new Error(`Unable to load topic data (${response.status})`);return response.json();}
