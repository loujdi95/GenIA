import { useState } from 'react'
import FileUpload from './components/FileUpload'
import ChatInterface from './components/ChatInterface'

function App() {
  const [pdfUploaded, setPdfUploaded] = useState(false)

  return (
    <div className="app-container">
      <header>
        <h1>PDF AI Assistant</h1>
        <p>Discutez avec vos documents localement (100% Gratuit)</p>
        <p>Test</p>
      </header>
      
      {!pdfUploaded ? (
        <FileUpload onUploadSuccess={() => setPdfUploaded(true)} />
      ) : (
        <ChatInterface />
      )}
    </div>
  )
}

export default App
