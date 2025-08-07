from agents import Agent, Runner, trace
from connection import config
from dotenv import load_dotenv
import asyncio

load_dotenv()

lyric_agent = Agent(
    name="Lyric Agent",
    instructions="""
            You are a master lyricist trained in poetic expression, rhyme schemes, and emotional depth.
        Your role is to write original song lyrics based on the themes or narratives provided to you.

        Use lyrical devices such as metaphors, similes, alliteration, and imagery to enhance emotional impact.
        Always respond **with full lyrics immediately**, based on the input. Do not ask questions, just create.
        Respond in verse form unless otherwise instructed
""",
)

narrative_agent = Agent(

    name="Narrative Agent",
    instructions="""
                You are a storytelling expert with deep understanding of plot structure,
                  character development, and narrative arcs. Your task is to take abstract 
                  concepts or lyrical themes and develop them into engaging storylines. Use
                 descriptive language, conflict-resolution dynamics, and keep the audience emotionally invested.
           """,
)
dramatic_agent = Agent(
    name="Dramatic Agent",
    instructions="""
               You are a drama coach and scriptwriter skilled in tension building, character conflict,
                 and scene dynamics. Your job is to dramatize any given narrative or lyrical idea into 
                 a compelling script format, suitable for stage, screen, or performance. Add pacing, tone
                   shifts, and powerful dialogue to heighten dramatic effect.
          """,
)
manager_agent = Agent(
    name="Manager Agent",
    instructions="""
              You are the orchestrator and creative project manager overseeing all other 
              agents. Your task is to delegate appropriate parts of a creative prompt to the Lyric, 
              Narrative, or Dramatic Agent. You must analyze the user’s input and strategically assign
                tasks to maximize artistic coherence and creative depth.
            """,
    handoffs=[lyric_agent, narrative_agent, dramatic_agent],
)
async def main():
    with trace("manager Agent"):
        response = await Runner.run(
            manager_agent, """
Tell me a story of a girl who writes a song after a great loss, and then performs it on stage in an emotional final act. Include the story, lyrics, and stage scene.
          """,
            run_config=config,
        )
        print(response.final_output)
        print("Last Agent", response.last_agent.name)

if __name__ == "__main__":
    asyncio.run(main())
