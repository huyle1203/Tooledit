import React from 'react';

export default function VideoPlayer({ videoUrl }: { videoUrl: string }) {
  return (
    <div className="relative bg-gray-800 rounded-xl overflow-hidden aspect-video">
      <video
        src={videoUrl}
        controls
        className="w-full h-full object-cover"
        autoPlay
        playsInline
      />
      <div className="absolute inset-0 bg-gradient-to-t from-black/80 to-transparent flex items-center justify-center">
        <button
          className="bg-red-600 hover:bg-red-700 text-white px-6 py-2 rounded-lg font-medium transition"
          onClick={() => alert('Tải xuống video...')}
        >
          Tải xuống
        </button>
      </div>
    </div>
  );
}
