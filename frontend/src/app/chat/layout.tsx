import { Metadata } from "next";

export const metadata: Metadata = {
  title: "AI Chatbot | Todo App",
  description: "Manage your tasks using natural language with our AI assistant",
};

export default function ChatLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <div className="flex flex-col h-screen bg-white dark:bg-gray-900">
      <header className="border-b py-4 px-6 bg-white dark:bg-gray-800">
        <h1 className="text-2xl font-bold text-gray-900 dark:text-white">AI Task Assistant</h1>
        <p className="text-sm text-gray-600 dark:text-gray-400">
          Manage your tasks using natural language
        </p>
      </header>
      <main className="flex-1 overflow-hidden">
        {children}
      </main>
    </div>
  );
}