import { useQuery } from "@tanstack/react-query";
import axios from "axios";

const API = import.meta.env.VITE_API_URL ?? "http://localhost:8000";

export default function Health() {
  const { data, isLoading, error } = useQuery({
    queryKey: ["health"],
    queryFn: async () => (await axios.get(`${API}/health`)).data,
  });

  if (isLoading) return <div className="p-6">Loading...</div>;
  if (error) return <div className="p-6">Error</div>;

  return (
    <div className="p-6">
      <pre className="bg-gray-100 p-4 rounded">{JSON.stringify(data, null, 2)}</pre>
    </div>
  );
}
