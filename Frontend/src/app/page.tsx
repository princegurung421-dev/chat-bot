import ChatInterface from "@/components/Chat/ChatInterface";

export default function Home() {
  return (
    <main className="min-h-screen relative bg-[url('/mountains-bg.png')] bg-cover bg-center">
      {/* Overlay to darken background for readability */}
      <div className="absolute inset-0 bg-black/60 backdrop-blur-sm z-0" />

      <div className="relative z-10">
        <ChatInterface />
      </div>
    </main>
  );
}
