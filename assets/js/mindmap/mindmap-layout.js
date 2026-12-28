export function topicToTree(topic){return{id:topic.id,title:topic.title,type:"topic",children:topic.concepts.map(c=>({...c,type:"concept",children:[]}))}}
