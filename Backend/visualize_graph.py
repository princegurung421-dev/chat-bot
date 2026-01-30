from dotenv import load_dotenv
load_dotenv()

from app.graph import app
import sys

def generate_graph():
    print("Generating graph visualization...")
    try:
        # Generate PNG
        png_bytes = app.get_graph().draw_mermaid_png()
        output_file = "graph_visualization.png"
        with open(output_file, "wb") as f:
            f.write(png_bytes)
        print(f"Graph image saved to: {output_file}")
    except Exception as e:
        print(f"Could not generate PNG: {e}")
        try:
            # Fallback to Mermaid syntax
            mermaid_syntax = app.get_graph().draw_mermaid()
            print("\nMermaid Syntax (copy to https://mermaid.live to view):")
            print(mermaid_syntax)
            
            with open("graph_visualization.mermaid", "w") as f:
                f.write(mermaid_syntax)
            print("Mermaid syntax saved to: graph_visualization.mermaid")
        except Exception as e2:
            print(f"Could not generate Mermaid syntax: {e2}")

if __name__ == "__main__":
    generate_graph()
